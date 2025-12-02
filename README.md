# Advent of Code 2025 🎄

My solutions for [Advent of Code 2025](https://adventofcode.com/2025) using Python.

## Quick Start

1. **Set up virtual environment** (recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

2. **Install dependencies**:
   ```bash
   python setup.py
   ```

3. **Create a new day**:
   ```bash
   python create_day.py 1
   ```

4. **Add your puzzle input** to `day01/input.txt` and test data to `day01/test_input.txt`

5. **Run your solution**:
   ```bash
   python day01/solution.py           # Use real input
   python day01/solution.py --test    # Use test input
   ```

## Project Structure

```
advent-of-code-25/
├── dayXX/                 # Individual day solutions
│   ├── solution.py        # Main solution code
│   ├── input.txt          # Puzzle input
│   └── test_input.txt     # Test/sample input
├── utils/                 # Shared utility functions
│   └── __init__.py        # Helper functions for common tasks
├── create_day.py          # Script to create new day folders
├── setup.py               # Project setup script
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

## Utilities Available

The `utils` module includes helpful functions:
- `read_input()`, `read_input_lines()`, `read_input_ints()` - Input parsing
- `grid_neighbors()`, `parse_grid()`, `find_in_grid()` - Grid operations
- `manhattan_distance()` - Distance calculations
- `dijkstra()` - Shortest path algorithm
- `gcd()`, `lcm()` - Mathematical functions
- `chunks()`, `transpose()`, `rotate_90()` - List/matrix operations
- And more!

## Running Solutions

```bash
# Run a specific day
python dayXX/solution.py

# Run with test input
python dayXX/solution.py --test

# Create a new day
python create_day.py <day_number>
```

## Dependencies

The project includes these useful packages:
- `numpy` - Numerical computing
- `scipy` - Scientific computing
- `networkx` - Graph algorithms
- `matplotlib` - Plotting
- `pandas` - Data manipulation
- `sympy` - Symbolic mathematics
- `more-itertools` - Extended iteration tools

## Progress

| Day | Part 1 | Part 2 | Notes |
|-----|--------|--------|-------|
| 01  | ⭐     | ⭐     | |
| 02  |        |        | |
| 03  |        |        | |
| 04  |        |        | |
| 05  |        |        | |
| ... |        |        | |

## Tips

- Use `--test` flag to run with sample input while developing
- Check out the utility functions in `utils/__init__.py` for common AoC patterns
- Each day's solution is self-contained in its folder
- Input files are gitignored for privacy