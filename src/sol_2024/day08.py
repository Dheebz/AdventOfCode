"""Advent of Code 2024 Day 08: Resonant Collinearity."""

from __future__ import annotations

from collections import defaultdict
from math import gcd

from src.solution import Solution

Point = tuple[int, int]

Data = tuple[dict[str, list[Point]], int, int]


def parse_input(raw: str) -> Data:
    """Parse the grid into antenna positions and dimensions.

    Args:
        raw: Puzzle input with ``.`` for empty cells and letters for antennas.

    Returns:
        Tuple with the antenna mapping, row count, and column count.
    """
    grid = raw.strip().splitlines()
    rows = len(grid)
    cols = len(grid[0])
    antennas: dict[str, list[Point]] = defaultdict(list)
    for r, line in enumerate(grid):
        for c, ch in enumerate(line):
            if ch != ".":
                antennas[ch].append((r, c))
    return antennas, rows, cols


def in_bounds(point: Point, rows: int, cols: int) -> bool:
    """Check whether a point lies within the grid bounds.

    Args:
        point: Row/column coordinate.
        rows: Number of rows in the grid.
        cols: Number of columns in the grid.

    Returns:
        True if `point` resides inside the grid.
    """
    r, c = point
    return 0 <= r < rows and 0 <= c < cols


def solve_part_one(data: Data) -> int:
    """Count all antinodes reachable via single leaps between identical antennas.

    Args:
        data: Parsed antenna positions and grid dimensions.

    Returns:
        Number of valid antinodes adjacent to collinear antenna pairs.
    """
    antennas, rows, cols = data
    antinodes: set[Point] = set()
    for positions in antennas.values():
        for i, a in enumerate(positions):
            for b in positions[i + 1 :]:
                dr = b[0] - a[0]
                dc = b[1] - a[1]
                p1 = (a[0] - dr, a[1] - dc)
                p2 = (b[0] + dr, b[1] + dc)
                if in_bounds(p1, rows, cols):
                    antinodes.add(p1)
                if in_bounds(p2, rows, cols):
                    antinodes.add(p2)
    return len(antinodes)


def solve_part_two(data: Data) -> int:
    """Count all antinodes reachable by walking along the line defined by antenna pairs.

    Args:
        data: Parsed antenna positions and grid dimensions.

    Returns:
        Number of grid points along all antenna lines.
    """
    antennas, rows, cols = data
    antinodes: set[Point] = set()
    for positions in antennas.values():
        if len(positions) < 2:
            continue
        for i, a in enumerate(positions):
            for b in positions[i + 1 :]:
                dr = b[0] - a[0]
                dc = b[1] - a[1]
                g = gcd(abs(dr), abs(dc))
                step = (dr // g, dc // g)

                # Walk backward from a
                r, c = a
                while in_bounds((r, c), rows, cols):
                    antinodes.add((r, c))
                    r -= step[0]
                    c -= step[1]

                # Walk forward from a
                r, c = a[0] + step[0], a[1] + step[1]
                while in_bounds((r, c), rows, cols):
                    antinodes.add((r, c))
                    r += step[0]
                    c += step[1]
    return len(antinodes)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=8, title="Resonant Collinearity")
