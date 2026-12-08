# https://adventofcode.com/2026/day/8
# --- Day 8: Word Pass ---

from math import isqrt

from helpers.utils import (
	read_input_from_main
)

TEST_INPUT = """Seed: abcde
Password start: 60
Password length: 8"""

def part1(data):
    seed, start, length = [line.split()[-1] for line in data]
    start, length = int(start), int(length)

    end = start + length - 1
    i = 0

    while len(seed) < end:
        seed += seed[i:2*i + 1][::-1]
        i += 1

    return seed[start - 1:end]


def part2(data):
    seed, start, length = [line.split()[-1] for line in data]
    start = int(start) + 10**14
    length = int(length)
    seed_length = len(seed)

    def letter_at(position):
        """Return the character at a 1-based position in the expanded string.

        With seed = "abcde", position 14 is the 3rd character added at step 4.
        Step 4 copies the four characters at positions 4 through 7 in
        reverse order, starting at position 7.

            Index in step      1   2   3   4
            Global position   12  13  14  15
            Source position    7   6   5   4
            Character          c   a   e   d
                                       ^

        The 3rd character comes from position 7 - 2 = 5, so return "e".
        If the source is past the seed, repeat the lookup from there.
        """
        while position > seed_length:
            # Count from 1 after the seed. Position 14 becomes p = 14 - 5 = 9.
            position_after_seed = position - seed_length

            # Step 1 adds 1 character, step 2 adds 2, and so on.
            # After step n, T(n) = n*(n + 1)/2 characters have been added.
            # Solving T(n) = p gives n² + n - 2p = 0, with discriminant
            # 1 - 4*1*(-2p) = 1 + 8p. The positive root rounded up gives n.
            #
            # To compute n with integers, use T(n-1) < p <= T(n), which
            # gives (2n-1)² <= 8p-1 < (2n+1)².
            # For p = 9, isqrt(71) is 8, so n = (8 + 1) // 2 = 4.
            step = (isqrt(8 * position_after_seed - 1) + 1) // 2

            # Skip the characters added in previous steps.
            previous_steps_length = step * (step - 1) // 2
            index_in_step = position_after_seed - previous_steps_length

            # The source block starts at position step and contains step characters.
            # Read it backwards from its last position, step + (step - 1).
            # Move back index_in_step - 1 places. The two -1 terms cancel:
            # (2 * step - 1) - (index_in_step - 1) = 2 * step - index_in_step.
            position = 2 * step - index_in_step

        return seed[position - 1]

    return "".join(letter_at(i) for i in range(start, start + length))


if __name__ == "__main__":
    test_input = TEST_INPUT.splitlines()
    r1 = part1(test_input)
    assert r1 == "dceacbed", r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == "gvdnvpjdntspjdgd", r1
    print(f"#1: {r1}")
    r2 = part2(test_input)
    assert r2 == "edebcaac", r2
    r2 = part2(data)
    assert r2 == "pjndgvtsppvntspj", r2
    print(f"#2: {r2}")
