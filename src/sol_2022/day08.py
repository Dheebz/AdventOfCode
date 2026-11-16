"""Treetop Tree House -- Advent of Code 2022 Day 8."""

from __future__ import annotations

from src.solution import Solution

Grid = list[list[int]]


def view_distance(grid: Grid, r: int, c: int, dr: int, dc: int) -> int:
    """Count steps until a tree of equal/greater height or edge."""
    rows, cols = len(grid), len(grid[0])
    height = grid[r][c]
    steps = 0
    r += dr
    c += dc
    while 0 <= r < rows and 0 <= c < cols:
        steps += 1
        if grid[r][c] >= height:
            break
        r += dr
        c += dc
    return steps


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Grid:
        """Return grid of tree heights."""
        return [
            [int(ch) for ch in line.strip()]
            for line in text.strip().splitlines()
            if line
        ]

    def part1(self, grid: Grid) -> int:
        """Count trees visible from outside the grid."""
        rows, cols = len(grid), len(grid[0])
        visible = 0
        for r in range(rows):
            for c in range(cols):
                height = grid[r][c]
                left = all(grid[r][i] < height for i in range(c))
                right = all(grid[r][i] < height for i in range(c + 1, cols))
                up = all(grid[i][c] < height for i in range(r))
                down = all(grid[i][c] < height for i in range(r + 1, rows))
                if left or right or up or down:
                    visible += 1
        return visible

    def part2(self, grid: Grid) -> int:
        """Highest scenic score."""
        rows, cols = len(grid), len(grid[0])
        best = 0
        for r in range(rows):
            for c in range(cols):
                score = (
                    view_distance(grid, r, c, -1, 0)
                    * view_distance(grid, r, c, 1, 0)
                    * view_distance(grid, r, c, 0, -1)
                    * view_distance(grid, r, c, 0, 1)
                )
                best = max(best, score)
        return best


solution = Puzzle(year=2022, day=8, title="Treetop Tree House")
