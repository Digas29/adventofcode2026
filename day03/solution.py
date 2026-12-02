import sys
from pathlib import Path

# python dayXX/solution.py [example.txt]  — defaults to input.txt
path = Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")
data = path.read_text().strip()


def part1(data: str):
    lines = data.splitlines()
    return None


def part2(data: str):
    lines = data.splitlines()
    return None


if __name__ == "__main__":
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
