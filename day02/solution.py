import sys
from pathlib import Path

# python dayXX/solution.py [example.txt]  — defaults to input.txt
path = Path(__file__).parent / (sys.argv[1] if len(sys.argv) > 1 else "input.txt")
data = path.read_text().strip()


def part1(data: str):
    program = data.splitlines()[0]
    pattern = "roygbv"
    current_pos = 0
    total_dist = 0
    dist = 0
    for pos in program:
        while pos != pattern[current_pos]:
            dist += 1
            current_pos += 1 
            if current_pos == len(pattern):
                current_pos = 0
        total_dist += dist
        dist = 1
        current_pos += 1 
        if current_pos == len(pattern):
            current_pos = 0
    if program[0] == 'r':
        total_dist+=6
    return total_dist

def next_letter(options:list, letter:str):
    best_option = {"r": "rvbgyo", "o": "orvbgy", "y":"yorvbg", "g": "gyorvb", "b": "bgyorv", "v": "vbgyor"}
    for next_letter in best_option[letter]:
        if next_letter in options:
            return next_letter
    return ""

def part2(data: str):
    program = data.splitlines()[0]
    pattern = "roygbv"
    new_program = ""
    letter_count = {letter: 0 for letter in pattern}
    for letter in program:
        letter_count[letter] += 1
    letter = pattern[0]
    print(len(letter_count.items()))
    while len(letter_count.items()) != 0:
        new_program += letter*letter_count[letter]
        letter_count.pop(letter)
        letter = next_letter(letter_count.keys(), letter)
    print(new_program)
    return part1(new_program)


if __name__ == "__main__":
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
