import sys
from collections import Counter
from math import prod
from pathlib import Path

# python dayXX/solution.py [example.txt]  — defaults to input.txt
path = Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")
data = path.read_text().strip()


def ranked(data: str) -> list[int]:
    """IDs from most to least common."""
    return [id_ for id_, _ in Counter(map(int, data.split())).most_common()]


def part1(data: str):
    return prod(ranked(data)[:3])


def part2(data: str):
    return prod(ranked(data)[-3:])


if __name__ == "__main__":
    example = "57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76"
    assert part1(example) == 186276 and part2(example) == 193050
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
