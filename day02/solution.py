import sys
from collections import Counter
from pathlib import Path

# python dayXX/solution.py [example.txt]  — defaults to input.txt
path = Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")
data = path.read_text().strip()

COLORS = "roygbv"


def travel(program: str) -> int:
    pos = total = 0  # start on red
    for color in program:
        nxt = COLORS.index(color)
        total += (nxt - pos - 1) % 6 + 1  # same color = full lap of 6
        pos = nxt
    return total


def part1(data: str):
    return travel(data.splitlines()[0])


def part2(data: str):
    # Greedy: the furthest move from color c is c itself (6), then c-1 (5), c-2 (4)...
    # so drain the current color, then step back to the nearest color still left.
    left = Counter(data.splitlines()[0])
    pos, program = 0, ""
    while left:
        color = next(COLORS[(pos - k) % 6] for k in range(6) if COLORS[(pos - k) % 6] in left)
        program += color * left.pop(color)
        pos = COLORS.index(color)
    return travel(program)


if __name__ == "__main__":
    for prog, want in [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]:
        assert part1(prog) == want, prog
    for prog, want in [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]:
        assert part2(prog) == want, prog
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
