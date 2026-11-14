"""Smoke Basin -- Advent of Code 2021 Day 9."""

from __future__ import annotations

from src.solution import Solution

Grid = list[list[int]]


def parse_input(raw: str) -> Grid:
    """Parse the heightmap into a 2D grid.

    Args:
        raw: Multiline input with digits representing heights.

    Returns:
        Grid of integer heights.
    """
    return [
        [int(ch) for ch in line.strip()]
        for line in raw.strip().splitlines()
        if line.strip()
    ]


def neighbors(grid: Grid, r: int, c: int) -> list[tuple[int, int]]:
    """Return adjacent positions within the grid bounds.

    Args:
        grid: Heightmap grid.
        r: Row index.
        c: Column index.

    Returns:
        List of valid neighbor coordinates.
    """
    adj = []
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            adj.append((nr, nc))
    return adj


def low_points(grid: Grid) -> list[tuple[int, int]]:
    """Collect low points that are lower than all neighbors.

    Args:
        grid: Heightmap grid.

    Returns:
        Coordinates of all low points.
    """
    lows = []
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            height = grid[r][c]
            if all(grid[nr][nc] > height for nr, nc in neighbors(grid, r, c)):
                lows.append((r, c))
    return lows


def solve_part_one(grid: Grid) -> int:
    """Sum the risk levels of all low points.

    Args:
        grid: Heightmap grid.

    Returns:
        Total risk level (height + 1) for each low point.
    """
    return sum(grid[r][c] + 1 for r, c in low_points(grid))


def basin_size(grid: Grid, start: tuple[int, int]) -> int:
    """Compute the size of the basin draining into the given low point.

    Args:
        grid: Heightmap grid.
        start: Coordinates of the basin starting point.

    Returns:
        Number of positions in the basin.
    """
    stack = [start]
    visited = {start}
    while stack:
        r, c = stack.pop()
        for nr, nc in neighbors(grid, r, c):
            if (nr, nc) not in visited and grid[nr][nc] != 9:
                visited.add((nr, nc))
                stack.append((nr, nc))
    return len(visited)


def solve_part_two(grid: Grid) -> int:
    """Multiply the three largest basin sizes together.

    Args:
        grid: Heightmap grid.

    Returns:
        Product of the sizes of the top three basins.
    """
    sizes = sorted((basin_size(grid, low) for low in low_points(grid)), reverse=True)
    return sizes[0] * sizes[1] * sizes[2]


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        """Parse the heightmap into a 2D grid."""
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        """Sum the risk levels of all low points."""
        return solve_part_one(data)

    def part2(self, data: Grid) -> int:
        """Multiply the three largest basin sizes together."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=9, title="Smoke Basin")
