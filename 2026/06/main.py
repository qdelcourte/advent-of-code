# https://adventofcode.com/2026/day/6
# --- Day 6: Obscured Airfield ---

from collections import defaultdict, deque

from helpers.utils import (
    read_input_from_main
)

TEST_INPUT = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

def adjacency_vertex_dict(data):
    adjacency = defaultdict(list)
    for line in data:
        source, neighbors = line.split("-")
        source = int(source)
        for neighbor in map(int, neighbors.split(",")):
            adjacency[source].append(neighbor)
            adjacency[neighbor].append(source)
    return adjacency


def bfs_distances(adj, c):
    distances = {c: 0}
    queue = deque([c])

    while queue:
        current = queue.popleft()
        for vertex in adj[current]:
            if vertex not in distances:
                distances[vertex] = distances[current] + 1
                queue.append(vertex)

    return distances


def part1(data):
    adjacencies = adjacency_vertex_dict(data)
    corners = [vertex for vertex, neighbors in adjacencies.items() if len(neighbors)==2]

    eccentricities = defaultdict(int)
    for corner in corners:
        distances = bfs_distances(adjacencies, corner)
        for vertex in adjacencies.keys():
            eccentricities[vertex] = max(eccentricities[vertex], distances[vertex])

    return min(eccentricities.items(), key=lambda x: x[1])[0]


def search(adjacencies, a_b_c__coordinates, d) -> tuple | None:
    distances = bfs_distances(adjacencies, d)
    anchors = a_b_c__coordinates.items()
    ref, (x0, y0) = next(iter(anchors))
    radius = distances[ref]

    solutions = []
    for dx in range(-radius, radius+1):
        x = x0 + dx
        dy = radius - abs(dx)

        for y in (y0 - dy, y0 + dy):
            if all(
                abs(x - ax) + abs(y - ay) == distances[node]
                for node, (ax, ay) in anchors
            ):
                solutions.append((x, y))

    return solutions[0] if len(solutions) == 1 else None


def part2(data, a_b_c__coordinates, d):
    adjacencies = adjacency_vertex_dict(data)

    # Enrich known coordinates in a single pass before searching for d.
    for vertex in adjacencies:
        if vertex != d and vertex not in a_b_c__coordinates and (solution := search(adjacencies, a_b_c__coordinates, vertex)) is not None:
            a_b_c__coordinates[vertex] = solution

    solution_d = search(adjacencies, a_b_c__coordinates, d)
    assert solution_d is not None, f"Vertex {d} does not have a unique solution after one pass."

    x, y = solution_d
    return f"{x},{y}"


if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input)
    assert r1 == 6, r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == 922, r1
    print(f"#1: {r1}")
    r2 = part2(test_input, {1: (11,20), 2: (10,22), 3: (12,20)}, 7)
    assert r2 == '12,22', r2
    r2 = part2(data, {1: (47,30), 2: (29,59), 3: (56,35)}, 2026)
    assert r2 == '33,42', r2
    print(f"#2: {r2}")
