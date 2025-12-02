#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import read_input_lines

print("lol")

def part1(lines):
    """Solve part 1"""
    # TODO: Implement solution for part 1
    pass

def part2(lines):
    """Solve part 2"""
    # TODO: Implement solution for part 2
    pass

def main():
    # Check if we should use test input
    use_test = len(sys.argv) > 1 and sys.argv[1] == '--test'
    
    # Read input
    lines = read_input_lines(1, test=use_test)
    
    # Solve parts
    result1 = part1(lines)
    result2 = part2(lines)
    
    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()