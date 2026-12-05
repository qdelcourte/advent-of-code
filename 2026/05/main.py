# https://adventofcode.com/2026/day/5
# --- Day 5: Rhythmic Factory ---

import re
from functools import reduce
from itertools import product

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


def apply(value: int, function: str) -> int:
    numbers = re.findall(r"\d+", function)

    if "*" in function:
        return value * int(numbers[0])
    if "/" in function:
        return value // int(numbers[0])
    if "->" in function:
        return int(str(value).replace(numbers[0], numbers[1]))
    if "oct" in function:
        return int(oct(value)[2:])
    if "bksp" in function:
        return int(str(value)[:-1] or "0")

    return int((str(value) if value != 0 else "") + numbers[0])


def part1(data):
    return sum({
        reduce(apply, funcs, 0)
        for i in range(1, 3 + 1)
        for funcs in product(data[0].split(), repeat=i)
    })


def part2(data):
    buttons = data[0].split()

    distinct_values, queue = {0}, [0]
    while queue:
        current = queue.pop()

        for button in buttons:
            value = apply(current, button)
            if value < 10_000 and value not in distinct_values:
                distinct_values.add(value)
                queue.append(value)

    return sum(distinct_values)

if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input)
    assert r1 == 4268, r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == 14373, r1
    print(f"#1: {r1}")
    r2 = part2(test_input)
    assert r2 == 35332647, r2
    r2 = part2(data)
    assert r2 == 41386628, r2
    print(f"#2: {r2}")
