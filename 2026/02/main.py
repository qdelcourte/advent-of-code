# https://adventofcode.com/2026/day/2
# --- Day 2: Fulminating Farmland ---

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """roygbv"""


def part1(data, program):
    waypoints = data[0]
    loop = waypoints * 2
    n = len(waypoints)

    total_distance = pos = 0
    for p in program:
        next_pos = loop.index(p, pos + 1)
        total_distance += next_pos - pos
        pos = next_pos % n

    return total_distance

def part2(data, program):
    waypoints = data[0]
    loop = waypoints * 2
    n = len(waypoints)

    pos = total_distance = 0
    remaining = list(program)
    while remaining:
        next_pos: int = max(loop.index(p, pos + 1) for p in remaining)
        total_distance += next_pos - pos
        pos = next_pos % n
        remaining.remove(loop[next_pos])

    return total_distance

if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input, "obbvb")
    assert r1 == 16, r1
    r1 = part1(test_input, "roygbv")
    assert r1 == 11, r1
    r1 = part1(test_input, "vbgyor")
    assert r1 == 30, r1
    r1 = part1(test_input, "vvvvvv")
    assert r1 == 35, r1
    data = read_input_from_main(__file__)
    r1 = part1(test_input, data[0])
    assert r1 == 3337, r1
    print(f"#1: {r1}")
    r2 = part2(test_input, "rybryb")
    assert r2 == 32, r2
    r2 = part2(test_input, "vrvbvg")
    assert r2 == 33, r2
    r2 = part2(test_input, "groovyyoyo")
    assert r2 == 55, r2
    r2 = part2(test_input, "roygbvroygbvroygbv")
    assert r2 == 103, r2
    r2 = part2(test_input, data[0])
    assert r2 == 5539, r2
    print(f"#2: {r2}")
