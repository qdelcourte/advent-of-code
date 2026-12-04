# https://adventofcode.com/2026/day/4
# --- Day 4: Perilous Pier ---

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

TEST_INPUT_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


def solve(barcodes):
    total = 0
    for barcode in barcodes:
        # Try pattern lengths from shortest to longest.
        for size in range(1, len(barcode) + 1):
            known = {}
            # Known characters mapped to the same pattern position must match.
            # In each column, all characters must match, ignoring '?'.
            if all(
                known.setdefault(i % size, char) == char
                for i, char in enumerate(barcode)
                if char != '?'
            ):
                # All mapped characters match so this pattern size is the minimum
                total += size
                break

    return total


def part1(data):
    return solve(data)

def part2(data):
    return solve(["".join(data)])


if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input)
    assert r1 == 16, r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == 8029, r1
    print(f"#1: {r1}")
    test_input = TEST_INPUT_2.splitlines()
    r2 = part2(test_input)
    assert r2 == 16, r2
    r2 = part2(data)
    assert r2 == 1605, r2
    print(f"#2: {r2}")
