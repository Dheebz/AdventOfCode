"""Advent of Code 2024 Day 04: Ceres Search."""

from __future__ import annotations

from src.solution import Solution

Grid = list[str]


def parse_input(raw: str) -> Grid:
    """Convert the raw grid text into a list of rows.

    Args:
        raw: Multi-line input where each line is a grid row.

    Returns:
        List of row strings representing the grid diagram.
    """
    return raw.strip().splitlines()


def solve_part_one(grid: Grid) -> int:
    """Count occurrences of the target word along straight lines.

    Args:
        grid: Character grid produced by `parse_input`.

    Returns:
        Number of times ``"XMAS"`` can be read in any of eight directions.
    """
    rows = len(grid)
    cols = len(grid[0])
    directions = [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    ]
    target = "XMAS"
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != target[0]:
                continue
            for dr, dc in directions:
                rr, cc = r, c
                for ch in target[1:]:
                    rr += dr
                    cc += dc
                    if not (0 <= rr < rows and 0 <= cc < cols and grid[rr][cc] == ch):
                        break
                else:
                    count += 1
    return count


def solve_part_two(grid: Grid) -> int:
    """Count crystals formed around letter ``"A"`` centers.

    Args:
        grid: Character grid from `parse_input`.

    Returns:
        Number of ``"A"`` cells whose diagonals form ``"MS"``/``"SM"`` pairs.
    """
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):
            if grid[r][c] != "A":
                continue
            diag1 = grid[r - 1][c - 1] + grid[r + 1][c + 1]
            diag2 = grid[r - 1][c + 1] + grid[r + 1][c - 1]
            if diag1 in {"MS", "SM"} and diag2 in {"MS", "SM"}:
                count += 1
    return count


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        return solve_part_one(data)

    def part2(self, data: Grid) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=4, title="Ceres Search")
