# https://adventofcode.com/2026/day/10
# --- Day 10: Icy Expanse ---

import heapq

from helpers.utils import (
    read_input_from_main, str_to_matrix, DIR4, manhattan
)

TEST_INPUT = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""


def parse(data):
    regions = []
    region = []
    for line in data:
        if line == '':
            regions.append(str_to_matrix(region, str))
            region = []
        else:
            region.append(line)
    else:
        regions.append(str_to_matrix(region, str))

    return regions


def dijkstra(shape, start, end, obstacles):
    queue, seen = [(0, start)], set()
    obstacles = set(obstacles)
    while queue:
        (cost, n) = heapq.heappop(queue)
        if n in seen: continue
        if n == end: return cost
        seen.add(n)
        for dx, dy in DIR4:
            (nx, ny) = (n[0] + dx, n[1] + dy)
            if 0 <= nx < shape[0] and 0 <= ny < shape[1] and (nx, ny) not in obstacles:
                heapq.heappush(queue, (cost + 1, (nx, ny)))

    return None


def a_star_broadcast(shape, starts, end, obstacles):
    def heuristic(pos: list):
        return max((manhattan(p, end) for p in pos))

    queue = [(heuristic(starts), 0, starts)]
    best_cost = { tuple(starts) : 0 }
    while queue:
        (_, cost, positions) = heapq.heappop(queue)

        if cost != best_cost[tuple(positions)]:
            continue

        if positions == [end]*len(positions):
            return cost

        for dx, dy in DIR4:
            new_positions = []
            moved = False
            for i, (x,y) in enumerate(positions):
                nx, ny = (x + dx, y + dy)
                if  0 <= nx < shape[0] and 0 <= ny < shape[1] and (nx, ny) not in obstacles[i]:
                    new_positions.append((nx,ny))
                    moved = True
                else:
                    new_positions.append((x, y))

            if not moved: continue

            next_state = tuple(new_positions)
            next_cost = cost + 1

            if next_cost >= best_cost.get(next_state, float('inf')):
                continue

            best_cost[next_state] = next_cost
            heapq.heappush(queue, (heuristic(new_positions) + next_cost, next_cost, new_positions))

    return None



def part1(data):
    regions = parse(data)

    total_cost = 1
    for region in regions:
        n_subregions = region[1].count('@')
        subregion_width = len(region[0]) // n_subregions
        inner_rows = region[1:-1]
        region_cost = 0

        for i in range(n_subregions):
            left = i * subregion_width + 1
            right = (i + 1) * subregion_width
            subregion = [row[left:right] for row in inner_rows]

            start = end = None
            obstacles = set()

            for y, row in enumerate(subregion):
                if start is None and '@' in row:
                    start = (row.index('@'), y)
                elif end is None and 'S' in row:
                    end = (row.index('S'), y)

                obstacles.update((x, y) for x, char in enumerate(row) if char == '#')

            size = (len(subregion[0]), len(subregion))
            region_cost += dijkstra(size, start, end, obstacles) or 0

        total_cost *= region_cost

    return total_cost


def part2(data):
    regions = parse(data)

    total_cost = 1
    for i, region in enumerate(regions, start=1):
        print('Start region', i)

        n_subregions = region[1].count('@')
        subregion_width = len(region[0]) // n_subregions
        inner_rows = region[1:-1]
        subregions = [
            [row[left + 1:left + subregion_width] for row in inner_rows]
            for left in range(0, n_subregions * subregion_width, subregion_width)
        ]

        starts = []
        obstacles = []
        end = None

        for index, subregion in enumerate(subregions):
            start = None
            blocked = set()

            for y, row in enumerate(subregion):
                if start is None and '@' in row:
                    start = (row.index('@'), y)
                elif index == 0 and end is None and 'S' in row:
                    end = (row.index('S'), y)

                blocked.update((x, y) for x, cell in enumerate(row) if cell == '#')

            starts.append(start)
            obstacles.append(blocked)

        first = subregions[0]
        size = (len(first[0]), len(first))
        total_cost *= a_star_broadcast(size, starts, end, obstacles) or 0

        print('End region', i)

    return total_cost

if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input)
    assert r1 == 48384, r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == 32281804800, r1
    print(f"#1: {r1}")
    r2 = part2(test_input)
    assert r2 == 11424, r2
    print('run real')
    r2 = part2(data)
    assert r2 == 689375232, r2
    print(f"#2: {r2}")
