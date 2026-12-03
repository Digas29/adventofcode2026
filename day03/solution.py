import sys
from itertools import combinations
from pathlib import Path

# python dayXX/solution.py [example.txt]  — defaults to input.txt
path = Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")
data = path.read_text().strip()

def parse_trees(data: str) -> set[tuple[int, int]]:
    return {(x, y) for y, row in enumerate(data.splitlines()) for x, cell in enumerate(row) if cell == "#"}


def part1(data: str):
    trees = parse_trees(data)
    max_size = len(data.splitlines())
    # each axis-aligned square = its top-left tree + a side length
    return sum(
        {(x + size, y), (x, y + size), (x + size, y + size)} <= trees
        for x, y in trees
        for size in range(1, max_size)
    )


def part2(data: str):
    trees = parse_trees(data)

    squares = set()  # frozensets of 4 corners, so each square counts once
    # sorted = reading order, so b is never above a; A->B is one side of the square
    for (x1, y1), (x2, y2) in combinations(sorted(trees, key=lambda t: (t[1], t[0])), 2):
        if x2 < x1:  # keep B down/right of A
            continue
        # rotate side (dx, dy) by 90° -> (-dy, dx) to find the other two corners
        dx, dy = x2 - x1, y2 - y1
        c = (x1 - dy, y1 + dx)
        d = (x2 - dy, y2 + dx)
        if c in trees and d in trees:
            squares.add(frozenset({(x1, y1), (x2, y2), c, d}))
    return len(squares)


if __name__ == "__main__":
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
