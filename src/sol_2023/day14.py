"""2023 Day 14: Parabolic Reflector Dish."""

from __future__ import annotations

from src.solution import Solution

Grid = list[list[str]]


def parse_input(raw: str) -> Grid:
    """Return grid as mutable list of lists."""
    return [list(line) for line in raw.strip().splitlines()]


def tilt(grid: Grid, direction: tuple[int, int]) -> None:
    """Tilt rocks in the given direction, mutating the grid.

    Process cells nearest the destination edge first so a moved rock is not
    encountered again and later rocks settle against it.
    """
    dr, dc = direction
    rows, cols = len(grid), len(grid[0])
    order_rows = range(rows) if dr <= 0 else range(rows - 1, -1, -1)
    order_cols = range(cols) if dc <= 0 else range(cols - 1, -1, -1)
    for r in order_rows:
        for c in order_cols:
            if grid[r][c] != "O":
                continue
            nr, nc = r, c
            while True:
                tr, tc = nr + dr, nc + dc
                if not (0 <= tr < rows and 0 <= tc < cols):
                    break
                if grid[tr][tc] != ".":
                    break
                nr, nc = tr, tc
            grid[r][c], grid[nr][nc] = ".", "O"


def spin_cycle(grid: Grid) -> None:
    """Perform one full spin cycle (N,W,S,E)."""
    tilt(grid, (-1, 0))
    tilt(grid, (0, -1))
    tilt(grid, (1, 0))
    tilt(grid, (0, 1))


def load(grid: Grid) -> int:
    """Compute north support beam load."""
    rows = len(grid)
    return sum(rows - r for r, row in enumerate(grid) for ch in row if ch == "O")


def solve_part_one(grid: Grid) -> int:
    """Load after tilting north."""
    grid = [row.copy() for row in grid]
    tilt(grid, (-1, 0))
    return load(grid)


def solve_part_two(grid: Grid) -> int:
    """Find the load after a billion cycles by skipping repeated states.

    States are recorded before each spin, so the target index is the first
    repeated state's index plus the remaining cycles modulo the period.
    """
    seen: dict[tuple[str, ...], int] = {}
    states: list[tuple[str, ...]] = []
    current = [row.copy() for row in grid]
    cycles = 1_000_000_000
    for i in range(cycles):
        state = tuple("".join(row) for row in current)
        if state in seen:
            start = seen[state]
            period = i - start
            remaining = (cycles - start) % period
            target_state = states[start + remaining]
            current = [list(row) for row in target_state]
            break
        seen[state] = i
        states.append(state)
        spin_cycle(current)
    else:
        # ran all cycles without repeat
        pass
    return load(current)


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=14, title="Parabolic Reflector Dish")
