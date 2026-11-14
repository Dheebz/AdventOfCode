"""Chiton -- Advent of Code 2021 Day 15."""

from __future__ import annotations

import heapq

from src.solution import Solution

Grid = list[list[int]]


def parse_input(raw: str) -> Grid:
    """Parse the risk level grid from the input.

    Args:
        raw: Multiline text of single-digit risk levels.

    Returns:
        Grid of integer risks.
    """
    return [
        [int(ch) for ch in line.strip()]
        for line in raw.strip().splitlines()
        if line.strip()
    ]


def neighbors(r: int, c: int, height: int, width: int) -> list[tuple[int, int]]:
    """List adjacent positions inside the grid.

    Args:
        r: Current row.
        c: Current column.
        height: Number of rows.
        width: Number of columns.

    Returns:
        Coordinates of neighbors (up/down/left/right).
    """
    adj = []
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < height and 0 <= nc < width:
            adj.append((nr, nc))
    return adj


def min_risk(grid: Grid) -> int:
    """Compute the minimum total risk path from top-left to bottom-right.

    Args:
        grid: Risk level grid.

    Returns:
        Minimum cumulative risk to reach the target.
    """
    height = len(grid)
    width = len(grid[0])
    target = (height - 1, width - 1)
    pq = [(0, 0, 0)]  # risk, row, col
    seen = {}
    while pq:
        risk, r, c = heapq.heappop(pq)
        if (r, c) == target:
            return risk
        if (r, c) in seen and seen[(r, c)] <= risk:
            continue
        seen[(r, c)] = risk
        for nr, nc in neighbors(r, c, height, width):
            next_risk = risk + grid[nr][nc]
            if seen.get((nr, nc), float("inf")) > next_risk:
                heapq.heappush(pq, (next_risk, nr, nc))
    raise ValueError("no path found")


def expand_grid(grid: Grid) -> Grid:
    """Expand the grid to the full five-times tiled version for Part Two.

    Args:
        grid: Original risk grid.

    Returns:
        Expanded grid where each tile increases the risk values.
    """
    height = len(grid)
    width = len(grid[0])
    full: Grid = [[0 for _ in range(width * 5)] for _ in range(height * 5)]
    for tile_r in range(5):
        for tile_c in range(5):
            increment = tile_r + tile_c
            for r in range(height):
                for c in range(width):
                    value = grid[r][c] + increment
                    while value > 9:
                        value -= 9
                    full[tile_r * height + r][tile_c * width + c] = value
    return full


def solve_part_one(grid: Grid) -> int:
    """Calculate minimum risk on the starting grid.

    Args:
        grid: Original risk grid.

    Returns:
        Minimum risk path total.
    """
    return min_risk(grid)


def solve_part_two(grid: Grid) -> int:
    """Calculate minimum risk on the expanded grid.

    Args:
        grid: Original risk grid.

    Returns:
        Minimum risk path total on the expanded grid.
    """
    expanded = expand_grid(grid)
    return min_risk(expanded)


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        """Parse the risk level grid from the input."""
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        """Calculate minimum risk on the starting grid."""
        return solve_part_one(data)

    def part2(self, data: Grid) -> int:
        """Calculate minimum risk on the expanded grid."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=15, title="Chiton")
