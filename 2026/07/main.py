# https://adventofcode.com/2026/day/7
# --- Day 7: Lava Flows ---

from collections import deque

from sympy import Matrix, symbols, linsolve

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


def parse(data):
    def point(value):
        return tuple(map(int, value.split(",")))

    coords, between, from_loc = {}, {}, {}

    for line in data:
        parts = line.split()
        name = parts[0]
        if "is at" in line:
            coords[name] = point(parts[-1])
        elif "is between" in line:
            between[name] = parts[-3], parts[-1]
        elif "from" in line:
            from_loc[name] = parts[-1], point(parts[-3])

    return coords, between, from_loc


def part1(data, location):
    coords, between, from_loc = parse(data)

    queue = deque([location])
    while queue and location not in coords:
        current = queue.popleft()
        if current in coords: continue

        if current in between:
            a, b = between[current]
            missing = [x for x in (a,b) if x not in coords]
            if not missing:
                ax, ay, bx, by = *coords[a], *coords[b]
                coords[current] = int((ax+bx)/2), int((ay+by)/2)
                continue
        else:
            origin, (dx, dy) = from_loc[current]
            if origin in coords:
                x, y = coords[origin]
                coords[current] = x + dx, y + dy
                continue
            missing = [origin]

        queue.extendleft(missing)
        queue.append(current)

    x, y = coords[location]
    return f"{x},{y}"


def part2(data, location):
    """
    Linear solve using sympy.linsolve

    Find a unique solution for X such that all the rules/equations are satisfied:

    X is between FS and CWMTWT <=> 2 * X - FS - CWMTWT = 0
    QFFTF is -153,+74 from CWMTWT <=> QFFTF - CWMTWT - [-153, 74] = 0
    MFJW is at 12015,13363 <=> MFJW - [12015, 13363] = 0
    ...
    """
    variables = {}
    def make_var(var):
        if var not in variables:
            variables[var] = Matrix(symbols(f"x_{var} y_{var}"))
        return variables[var]

    def vector(text):
        return Matrix([int(value) for value in text.split(",")])

    equations = []
    for line in data:
        parts = line.split()
        if "is at" in line:
            equations.extend(make_var(parts[0]) - vector(parts[-1]))
        elif "is between" in line:
            equations.extend(2 * make_var(parts[0]) - make_var(parts[-3]) - make_var(parts[-1]))
        elif "from" in line:
            equations.extend(make_var(parts[0]) - make_var(parts[-1]) - vector(parts[-3]),)

    var_sym = [coord for var in variables.values() for coord in var]
    solutions = linsolve(equations, var_sym)
    assert len(solutions) == 1

    x_sym, y_sym = variables[location]
    values = dict(zip(var_sym, next(iter(solutions))))

    return f"{values[x_sym]},{values[y_sym]}"


if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input, 'SHOVEL')
    assert r1 == "10185,13797", r1
    data = read_input_from_main(__file__)
    r1 = part1(data, 'SHOVEL')
    assert r1 == "11864,12266", r1
    print(f"#1: {r1}")
    r2 = part2(data, 'X')
    assert r2 == "12868,12000", r2
    print(f"#2: {r2}")
