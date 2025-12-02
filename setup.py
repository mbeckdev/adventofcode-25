#!/usr/bin/env python3
"""
Setup script for Advent of Code 2025 project
"""
import os
import sys
import subprocess

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"Running: {description}")
    try:
        subprocess.run(command, shell=True, check=True)
        print(f"✓ {description} completed successfully")
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed: {e}")
        return False
    return True

def setup_project():
    """Set up the Advent of Code project."""
    print("🎄 Setting up Advent of Code 2025 project...")
    
    # Check if we're in a virtual environment
    if sys.prefix == sys.base_prefix:
        print("\n⚠️  You're not in a virtual environment.")
        print("It's recommended to create one:")
        print("  python -m venv venv")
        print("  .\\venv\\Scripts\\activate  (Windows)")
        print("  source venv/bin/activate  (Linux/Mac)")
        print("\nContinuing anyway...\n")
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        return False
    
    # Create necessary directories
    directories = ["inputs", "solutions"]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created directory: {directory}")
    
    print("\n🎉 Project setup completed!")
    print("\nNext steps:")
    print("1. Get your puzzle input from https://adventofcode.com/2025")
    print("2. Create a new day with: python create_day.py <day_number>")
    print("3. Add your input to dayXX/input.txt")
    print("4. Implement your solution in dayXX/solution.py")
    print("5. Run with: python dayXX/solution.py")
    
    return True

if __name__ == "__main__":
    setup_project()