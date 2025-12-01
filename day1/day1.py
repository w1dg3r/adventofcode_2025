import os
import sys
# Add the parent directory of this file to the module search path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from aoc_engine import InputParser

def day1():
    parser = InputParser(os.path.join(os.path.dirname(__file__), "input.txt"))
    def parse_instruction(line):
        return (line[0], int(line[1:]))
    
    parsed_lines = parser.read_lines(parser=parse_instruction)

    N = 100
    x = 50
    hits = 0      # times we end exactly at 0
    passed = 0    # times we pass over 0 on the way

    for direction, value in parsed_lines:
        old_x = x

        if direction == "R":
            x = (x + value) % N

            dist0 = (N - old_x) % N
            if dist0 == 0:
                dist0 = N

        elif direction == "L":
            x = (x - value) % N

            dist0 = old_x % N
            if dist0 == 0:
                dist0 = N
        else:
            # ignore unknown directions for safety
            continue

        # how many times did we hit 0 during this move?
        if value < dist0:
            zeros_on_path = 0
        else:
            zeros_on_path = 1 + (value - dist0) // N

        if x == 0:
            hits += 1
            if zeros_on_path > 0:
                passed += zeros_on_path - 1
        else:
            passed += zeros_on_path

    print("Stopped at zero part1:", hits)
    print("Passed at zero part2:", passed)
    print("Total zeros part2:", hits + passed)

if __name__ == "__main__":
    day1()