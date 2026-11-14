"""Advent of Code 2024 Day 10: Hoof It."""

from __future__ import annotations

from collections.abc import Iterable
from functools import cache

from src.solution import Solution

Grid = list[list[int]]

Point = tuple[int, int]


def parse_input(raw: str) -> Grid:
    """Parse the grid of hoof heights.

    Args:
        raw: Multi-line string where each character is a digit height.

    Returns:
        Grid represented as a list of rows of integers.
    """
    return [[int(ch) for ch in line.strip()] for line in raw.strip().splitlines()]


def neighbors(r: int, c: int, rows: int, cols: int) -> Iterable[Point]:
    """Yield valid neighboring coordinates in four directions.

    Args:
        r: Row position.
        c: Column position.
        rows: Total rows in `grid`.
        cols: Total columns in `grid`.

    Yields:
        Adjacent coordinates that remain within bounds.
    """
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            yield nr, nc


def solve_part_one(grid: Grid) -> int:
    """Count reachable height-9 endpoints from all zero cells.

    Args:
        grid: Height grid produced by `parse_input`.

    Returns:
        Total reachable ``9`` tiles from ``0`` cells following increments of 1.
    """
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 0:
                continue
            stack = [(r, c)]
            seen: set[Point] = set()
            reachable_nines: set[Point] = set()
            while stack:
                cr, cc = stack.pop()
                height = grid[cr][cc]
                for nr, nc in neighbors(cr, cc, rows, cols):
                    if grid[nr][nc] != height + 1:
                        continue
                    if grid[nr][nc] == 9:
                        reachable_nines.add((nr, nc))
                    elif (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            total += len(reachable_nines)
    return total


def solve_part_two(grid: Grid) -> int:
    """Count ascending paths starting from height zero cells.

    Args:
        grid: Height grid produced by `parse_input`.

    Returns:
        Total number of strictly increasing paths ending at ``9`` values.
    """
    rows, cols = len(grid), len(grid[0])

    @cache
    def paths_from(r: int, c: int) -> int:
        """Count paths from a specific cell using cached recursion.

        Args:
            r: Row coordinate.
            c: Column coordinate.

        Returns:
            Number of ascending paths from ``(r, c)`` to height ``9``.
        """
        height = grid[r][c]
        if height == 9:
            return 1
        total = 0
        for nr, nc in neighbors(r, c, rows, cols):
            if grid[nr][nc] == height + 1:
                total += paths_from(nr, nc)
        return total

    total = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0:
                total += paths_from(r, c)
    return total


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        return solve_part_one(data)

    def part2(self, data: Grid) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=10, title="Hoof It")
