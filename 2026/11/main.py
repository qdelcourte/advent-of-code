# https://adventofcode.com/2026/day/11
# --- Day 11: Sprawling Warehouse ---

import operator
from functools import reduce

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

ops = {
    ">": operator.gt,
    "<": operator.lt,
    "+": operator.add,
    "-": operator.sub,
}

def part1(data):
    return reduce(lambda acc, x: (
        ops[p[3]](*((int(p[2]), acc) if p[2] != 'acc' else (acc, int(p[4]))))
        if (p := x.split()) and 'if' not in p or ('if' in p and ops[p[-2]](acc, int(p[-1])))
        else acc
    ), data, 2026)


def part2(data):
    """
    Finds all initial `acc` values that lead to the target after executing
    the given sequence of operations.

    Each interval `(low, high)` represents all possible integer values
    from `low` through `high`, inclusive. The search starts with the
    singleton interval `(acc, acc)` and processes the operations in reverse.

    For each interval, the executed branch reverses the operation and keeps
    the previous values for which the condition was true. The skipped branch
    keeps the previous values for which the condition was false, since
    skipping leaves `acc` unchanged. An unconditional operation has only
    an executed branch.

    After each step, empty intervals are discarded and overlapping or
    adjacent intervals are merged. The remaining intervals represent all
    valid initial values once every operation has been reversed.

    Branching Trace Example:
        Reversing `acc = acc + 10 if acc < 50` from the interval `(45, 45)`:
        - Branch 1 (executed): subtracting 10 gives `(35, 35)`.
          Since 35 < 50, this interval is kept.
        - Branch 2 (skipped): `(45, 45)` contains no value >= 50,
          so this branch produces an empty interval and is discarded.
    """
    intervals = [(2026, 2026)]

    for line in reversed(data):
        parts = line.split()
        (op, v, comp, vcomp) = (
            parts[3],
            int(parts[2 if parts[2] != 'acc' else 4]),
            parts[-2] if 'if' in parts else None,
            int(parts[-1]) if 'if' in parts else 0,
        )

        candidates: list[tuple[int, int]] = []
        for low, high in intervals:
            # BRANCH 1: Operation executed
            # 1. Invert the operation:
            prev_low, prev_high = (low - v, high - v) if op == "+" else (v - high, v - low)

            # 2. Apply condition on prev_acc:
            if comp == '>':
                prev_low = max(prev_low, vcomp + 1)
            elif comp == '<':
                prev_high = min(prev_high, vcomp - 1)

            if prev_low <= prev_high:
                candidates.append((prev_low, prev_high))

            # BRANCH 2: Operation skipped (condition was false)
            if comp is not None:
                prev_low, prev_high = low, high
                if comp == '>':
                    prev_high = min(prev_high, vcomp)
                elif comp == '<':
                    prev_low = max(prev_low, vcomp)

                if prev_low <= prev_high:
                    candidates.append((prev_low, prev_high))

        # Merge candidates
        merged = []
        for low, high in sorted(candidates):
            if merged and low <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], high))
            else:
                merged.append((low, high))

        intervals = merged
        if not intervals: break

    return sum(high - low + 1 for low, high in intervals)


if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input)
    assert r1 == 3545, r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == 11308179, r1
    print(f"#1: {r1}")
    r2 = part2(test_input)
    assert r2 == 40, r2
    r2 = part2(data)
    assert r2 == 195379483428990, r2
    print(f"#2: {r2}")
