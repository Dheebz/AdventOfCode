"""Sea Cucumber -- Advent of Code 2021 Day 25."""

from __future__ import annotations

from src.solution import Solution

Grid = list[list[str]]


def parse_input(raw: str) -> Grid:
    """Parse the initial sea cucumber grid.

    Args:
        raw: Multiline grid with ``.`` empty spaces and ``>``/``v`` cucumbers.

    Returns:
        Grid as a list of rows.
    """
    return [list(line.strip()) for line in raw.strip().splitlines() if line.strip()]


def step(grid: Grid) -> tuple[Grid, bool]:
    """Perform one movement step for the cucumbers.

    Args:
        grid: Current grid state.

    Returns:
        Tuple of (new grid, whether any cucumber moved).
    """
    moved = False
    height = len(grid)
    width = len(grid[0])

    new_grid = [row[:] for row in grid]
    # move east
    for r in range(height):
        for c in range(width):
            if grid[r][c] == ">":
                nc = (c + 1) % width
                if grid[r][nc] == ".":
                    new_grid[r][c] = "."
                    new_grid[r][nc] = ">"
                    moved = True
    grid_after_east = [row[:] for row in new_grid]
    # move south
    for r in range(height):
        for c in range(width):
            if grid_after_east[r][c] == "v":
                nr = (r + 1) % height
                if grid_after_east[nr][c] == ".":
                    new_grid[r][c] = "."
                    new_grid[nr][c] = "v"
                    moved = True
    return new_grid, moved


def solve_part_one(grid: Grid) -> int:
    """Count how many steps occur before the cucumbers stop.

    Args:
        grid: Initial sea cucumber grid.

    Returns:
        Step count when no cucumber can move.
    """
    current = grid
    steps = 0
    while True:
        steps += 1
        current, moved = step(current)
        if not moved:
            return steps


def solve_part_two(input_data: object) -> str:
    """Provide the celebratory message for part two.

    Args:
        input_data: Unused placeholder input.

    Returns:
        Fixed string ``"Merry Christmas!"``.
    """
    return "Merry Christmas!"


class Puzzle(Solution[Grid]):
    def parse(self, text: str) -> Grid:
        """Parse the initial sea cucumber grid."""
        return parse_input(text)

    def part1(self, data: Grid) -> int:
        """Count how many steps occur before the cucumbers stop."""
        return solve_part_one(data)

    def part2(self, data: Grid) -> None:
        return None


solution = Puzzle(year=2021, day=25, title="Sea Cucumber")
