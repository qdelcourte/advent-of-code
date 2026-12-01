# https://adventofcode.com/2026/day/1
# --- Day 1: Dusty Shed ---

from collections import Counter
from math import prod

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def solve(data, *, part2=False):
    c = Counter(data)
    return prod(int(v) for v, _ in (c.most_common()[-3:] if part2 else c.most_common(3)))


if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = solve(test_input)
    assert r1 == 186276, r1
    data = read_input_from_main(__file__)
    r1 = solve(data)
    assert r1 == 26547168, r1
    print(f"#1: {r1}")
    r2 = solve(test_input, part2=True)
    assert r2 == 193050, r2
    r2 = solve(data, part2=True)
    assert r2 == 44242704, r2
    print(f"#2: {r2}")
