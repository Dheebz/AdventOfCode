"""Dumbo Octopus -- Advent of Code 2021 Day 11."""

from __future__ import annotations

from src.solution import Solution

Grid = list[list[int]]


def parse_input(raw: str) -> Grid:
    """Parse the input grid of octopus energy levels.

    Args:
        raw: Multiline text with a digit per column.

    Returns:
        2D grid of integers representing starting energies.
    """
    return [
        [int(ch) for ch in line.strip()]
        for line in raw.strip().splitlines()
        if line.strip()
    ]


def neighbors(r: int, c: int, height: int, width: int) -> list[tuple[int, int]]:
    """List neighboring coordinates including diagonals.

    Args:
        r: Row index.
        c: Column index.
        height: Number of rows in the grid.
        width: Number of columns in the grid.

    Returns:
        Coordinates of adjacent cells within bounds.
    """
    adj = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width:
                adj.append((nr, nc))
    return adj


def step(grid: Grid) -> int:
    """Advance the grid by one simulation step.

    Args:
        grid: Mutable energy grid (will be mutated).

    Returns:
        Number of flashes triggered during the step.
    """
    height = len(grid)
    width = len(grid[0])
    flashed = [[False] * width for _ in range(height)]
    for r in range(height):
        for c in range(width):
            grid[r][c] += 1

    changed = True
    while changed:
        changed = False
        for r in range(height):
            for c in range(width):
                if grid[r][c] > 9 and not flashed[r][c]:
                    flashed[r][c] = True
                    changed = True
                    for nr, nc in neighbors(r, c, height, width):
                        grid[nr][nc] += 1

    flashes = 0
    for r in range(height):
        for c in range(width):
            if flashed[r][c]:
                flashes += 1
                grid[r][c] = 0
    return flashes


def solve_part_one(grid: Grid) -> int:
    """Count total flashes after 100 steps.

    Args:
        grid: Starting energy grid.

    Returns:
        Total number of flashes after 100 steps.
    """
    grid = [row[:] for row in grid]
    flashes = 0
    for _ in range(100):
        flashes += step(grid)
    return flashes


def solve_part_two(grid: Grid) -> int:
    """Find the first step where every octopus flashes.

    Args:
        grid: Starting energy grid.

    Returns:
        Step index (1-based) when all octopuses flash simultaneously.
    """
    grid = [row[:] for row in grid]
    total = len(grid) * len(grid[0])
    step_num = 1
    while True:
        if step(grid) == total:
            return step_num
        step_num += 1


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        """Parse the input grid of octopus energy levels."""
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        """Count total flashes after 100 steps."""
        return solve_part_one(data)

    def part2(self, data: Grid) -> int:
        """Find the first step where every octopus flashes."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=11, title="Dumbo Octopus")
