# https://adventofcode.com/2026/day/3
# --- Day 3: Foggy Forest ---

from helpers.utils import (
	read_input_from_main
)

s1_1 = ["#...#",".....",".....",".....","#...#"]
s1_2 = [".#..#",".....",".....",".#..#","....."]
s1_3 = [".....",".....",".##..",".##..","....."]
s1_4 = ["#.###",".##.#","##.##",".#.#.",".##.#"]
s2_1 = ["#..#",".##.",".##.","#..#"]
s5 = ["#.#.#",".....","#.#.#",".....","#.#.#"]
s30 = ["#####","#####","#####","#####","#####"]

s1_5 = [".#...","....#",".....","#....","...#."]
s1_6 = ["..#..",".....","#...#",".....","..#.."]
s1_7 = ["....#..",".......","#......",".......","......#",".......","..#...."]

s6_1 = ["#..#..#",".......",".......","#..#..#",".......",".......","#..#..#"]
s6_2 = ["..#....","....#..",".#....#","...#...","#....#.","..#....","....#.."]

s196 = ["#######","#######","#######","#######","#######","#######","#######"]

def solve(data, allow_rotation=False):
    trees = {
        (x, y)
        for y, row in enumerate(data)
        for x, char in enumerate(row)
        if char == "#"
    }

    r = 0
    for ax, ay in trees:
        for bx, by in trees:
            dx, dy = bx - ax, by - ay
            if not allow_rotation and dy != 0: continue
            # skip left direction or upper direction => avoid duplication
            if dx <= 0 or dy < 0: continue
            # compute the next 2 corners in that direction
            if (ax - dy, ay + dx) in trees and (bx - dy, by + dx) in trees:
                r += 1

    return r

def part1(data):
    return solve(data, allow_rotation=False)

def part2(data):
    return solve(data, allow_rotation=True)

if __name__ == "__main__":
    r1 = part1(s1_1), part1(s1_2), part1(s1_3), part1(s1_4)
    assert r1 == (1,1,1,1), r1
    r1 = part1(s2_1)
    assert r1 == 2, r1
    r1 = part1(s5), part1(s30)
    assert r1 == (5, 30), r1
    data = read_input_from_main(__file__)
    r1 = part1(data)
    assert r1 == 394, r1
    print(f"#1: {r1}")
    r2 = part2(s1_1), part2(s1_5), part2(s1_6), part2(s1_7)
    assert r2 == (1,1,1,1), r2
    r2 = part2(s6_1), part2(s6_2)
    assert r2 == (6, 6), r2
    r2 = part2(s5), part2(s196)
    assert r2 == (6, 196), r2
    data = read_input_from_main(__file__)
    r2 = part2(data)
    assert r2 == 1968, r2
    print(f"#2: {r2}")
