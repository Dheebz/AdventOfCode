"""Advent of Code 2024 Day 12: Garden Groups."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from src.solution import Solution

Grid = list[str]

Point = tuple[int, int]


def parse_input(raw: str) -> Grid:
    """Parse the garden grid into rows.

    Args:
        raw: Multi-line input describing the garden layout.

    Returns:
        List of row strings.
    """
    return raw.strip().splitlines()


def neighbors(r: int, c: int, rows: int, cols: int) -> Iterable[Point]:
    """Yield orthogonal neighbors within the grid bounds.

    Args:
        r: Current row index.
        c: Current column index.
        rows: Total number of rows.
        cols: Total number of columns.

    Yields:
        Neighbor coordinates (row, col) inside the grid.
    """
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            yield nr, nc


def flood_region(grid: Grid, start: Point, visited: set[Point]) -> set[Point]:
    """Flood-fill a region of matching characters starting at `start`.

    Args:
        grid: List of row strings.
        start: Starting coordinate for the flood.
        visited: Set tracking already visited coordinates.

    Returns:
        Set of coordinates belonging to the flood-filled region.
    """
    rows, cols = len(grid), len(grid[0])
    target = grid[start[0]][start[1]]
    region: set[Point] = set()
    queue = deque([start])
    visited.add(start)
    while queue:
        r, c = queue.popleft()
        region.add((r, c))
        for nr, nc in neighbors(r, c, rows, cols):
            if (nr, nc) not in visited and grid[nr][nc] == target:
                visited.add((nr, nc))
                queue.append((nr, nc))
    return region


def region_perimeter(region: set[Point], rows: int, cols: int) -> int:
    """Compute the perimeter of a region based on exposed edges.

    Args:
        region: Coordinates forming the region.
        rows: Number of rows in the grid.
        cols: Number of columns in the grid.

    Returns:
        Integer perimeter of the region.
    """
    perim = 0
    for r, c in region:
        for nr, nc in neighbors(r, c, rows, cols):
            if (nr, nc) not in region:
                perim += 1
        # edges at boundary of grid
        if r == 0:
            perim += 1
        if r == rows - 1:
            perim += 1
        if c == 0:
            perim += 1
        if c == cols - 1:
            perim += 1
    return perim


def region_sides(region: set[Point]) -> int:
    """Count convex and concave corners, which equals the side count."""
    corners = 0
    for r, c in region:
        for dr, dc in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
            vertical = (r + dr, c) in region
            horizontal = (r, c + dc) in region
            diagonal = (r + dr, c + dc) in region
            if (not vertical and not horizontal) or (
                vertical and horizontal and not diagonal
            ):
                corners += 1
    return corners


def solve(grid: Grid) -> tuple[int, int]:
    """Compute both puzzle parts from the grid.

    Args:
        grid: Parsed garden grid.

    Returns:
        Tuple containing part1 and part2 results.
    """
    rows, cols = len(grid), len(grid[0])
    visited: set[Point] = set()
    part1 = 0
    part2 = 0
    for r in range(rows):
        for c in range(cols):
            if (r, c) in visited:
                continue
            region = flood_region(grid, (r, c), visited)
            area = len(region)
            perim = region_perimeter(region, rows, cols)
            sides = region_sides(region)
            part1 += area * perim
            part2 += area * sides
    return part1, part2


def solve_part_one(grid: Grid) -> int:
    """Compute part one result (total area times perimeter).

    Args:
        grid: Parsed garden grid.

    Returns:
        Summed area-perimeter product of each region.
    """
    part1, _ = solve(grid)
    return part1


def solve_part_two(grid: Grid) -> int:
    """Compute part two result (total area times region sides).

    Args:
        grid: Parsed garden grid.

    Returns:
        Summed area-side product of each region.
    """
    _, part2 = solve(grid)
    return part2


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        return solve_part_one(data)

    def part2(self, data: Grid) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=12, title="Garden Groups")
