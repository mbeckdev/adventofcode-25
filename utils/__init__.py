"""
Utility functions for Advent of Code 2025
"""
import os
from typing import List, Any

def read_input(day: int, test: bool = False) -> str:
    """Read input file for a given day."""
    filename = f"test_input.txt" if test else f"input.txt"
    filepath = os.path.join(f"day{day:02d}", filename)
    
    if not os.path.exists(filepath):
        print(f"Input file {filepath} not found!")
        return ""
    
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read().strip()

def read_input_lines(day: int, test: bool = False) -> List[str]:
    """Read input file and return as list of lines."""
    content = read_input(day, test)
    return content.split('\n') if content else []

def read_input_ints(day: int, test: bool = False) -> List[int]:
    """Read input file and return as list of integers."""
    lines = read_input_lines(day, test)
    return [int(line) for line in lines if line.strip()]

def grid_neighbors(row: int, col: int, rows: int, cols: int, include_diagonal: bool = False) -> List[tuple]:
    """Get valid neighbors of a grid position."""
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    if include_diagonal:
        directions.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
    
    neighbors = []
    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < rows and 0 <= new_col < cols:
            neighbors.append((new_row, new_col))
    
    return neighbors

def manhattan_distance(p1: tuple, p2: tuple) -> int:
    """Calculate Manhattan distance between two points."""
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def parse_grid(lines: List[str]) -> List[List[str]]:
    """Parse lines into a 2D grid."""
    return [list(line) for line in lines]

def find_in_grid(grid: List[List[str]], target: str) -> List[tuple]:
    """Find all positions of a target character in a grid."""
    positions = []
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == target:
                positions.append((row, col))
    return positions

def dijkstra(graph: dict, start: Any, end: Any = None) -> dict:
    """Dijkstra's shortest path algorithm."""
    import heapq
    
    distances = {node: float('infinity') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_distance, current = heapq.heappop(pq)
        
        if current in visited:
            continue
            
        visited.add(current)
        
        if end and current == end:
            break
            
        for neighbor, weight in graph.get(current, []):
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances

def gcd(a: int, b: int) -> int:
    """Greatest common divisor using Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return a

def lcm(a: int, b: int) -> int:
    """Least common multiple."""
    return abs(a * b) // gcd(a, b)

def chunks(lst: List[Any], n: int) -> List[List[Any]]:
    """Split a list into chunks of size n."""
    return [lst[i:i + n] for i in range(0, len(lst), n)]

def transpose(matrix: List[List[Any]]) -> List[List[Any]]:
    """Transpose a matrix."""
    return list(map(list, zip(*matrix)))

def rotate_90(matrix: List[List[Any]]) -> List[List[Any]]:
    """Rotate a matrix 90 degrees clockwise."""
    return [list(row) for row in zip(*matrix[::-1])]

def binary_search(arr: List[int], target: int) -> int:
    """Binary search returning index or -1 if not found."""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1