"""
Script to create a new day folder with template files
"""
import os
import sys

def create_day(day_num):
    day_folder = f"day{day_num:02d}"
    
    # Create folder if it doesn't exist
    if not os.path.exists(day_folder):
        os.makedirs(day_folder)
        print(f"Created folder: {day_folder}")
    
    # Create solution.py
    solution_template = f'''#!/usr/bin/env python3
"""
Advent of Code 2025 - Day {day_num}
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import read_input_lines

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
    lines = read_input_lines({day_num}, test=use_test)
    
    # Solve parts
    result1 = part1(lines)
    result2 = part2(lines)
    
    print(f"Part 1: {{result1}}")
    print(f"Part 2: {{result2}}")

if __name__ == "__main__":
    main()
'''
    
    solution_path = os.path.join(day_folder, "solution.py")
    if not os.path.exists(solution_path):
        with open(solution_path, 'w', encoding='utf-8') as f:
            f.write(solution_template)
        print(f"Created: {solution_path}")
    
    # Create input files
    for filename in ["input.txt", "test_input.txt"]:
        filepath = os.path.join(day_folder, filename)
        if not os.path.exists(filepath):
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# Place {'test ' if 'test' in filename else ''}input for Day {day_num} here\n")
            print(f"Created: {filepath}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python create_day.py <day_number>")
        sys.exit(1)
    
    try:
        day = int(sys.argv[1])
        if not (1 <= day <= 25):
            raise ValueError("Day must be between 1 and 25")
        create_day(day)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)