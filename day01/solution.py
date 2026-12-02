import sys
from pathlib import Path

# python dayXX/solution.py [example.txt]  — defaults to input.txt
path = Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")
data = path.read_text().strip()


def count_ids(lines: list):
    counts = {}
    for line in lines:
        value = int(line)
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1
    return counts


def part1(data: str):
    lines = data.splitlines()
    counts = count_ids(lines)

    sorted_by_values = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    total = 1
    for item in sorted_by_values[:3]:
        total *= item[0]
    return total


def part2(data: str):
    lines = data.splitlines()
    counts = count_ids(lines)

    sorted_by_values = sorted(counts.items(), key=lambda item: item[1])
    total = 1
    for item in sorted_by_values[:3]:
        total *= item[0]
    return total


if __name__ == "__main__":
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
