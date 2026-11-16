"""2023 Day 21: Step Counter."""

from __future__ import annotations

from src.solution import Solution

Grid = list[str]

Point = tuple[int, int]


def parse_input(raw: str) -> tuple[Grid, Point]:
    """Return grid and start position."""
    grid = raw.strip().splitlines()
    for r, row in enumerate(grid):
        c = row.find("S")
        if c != -1:
            return grid, (r, c)
    raise ValueError("Start not found")


def finite_reachable(grid: Grid, start: Point, steps: int) -> int:
    """Reachable tiles within finite grid."""
    rows, cols = len(grid), len(grid[0])
    frontier: set[Point] = {start}
    for _ in range(steps):
        new_frontier: set[Point] = set()
        for r, c in frontier:
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                    new_frontier.add((nr, nc))
        frontier = new_frontier
    return len(frontier)


def infinite_reachable(grid: Grid, start: Point, steps: int) -> int:
    """Reachable tiles on infinite repeating grid after given steps."""
    frontier: set[Point] = {(0, 0)}
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    for _ in range(steps):
        new_frontier: set[Point] = set()
        for r, c in frontier:
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                gr = (nr + sr) % rows
                gc = (nc + sc) % cols
                if grid[gr][gc] != "#":
                    new_frontier.add((nr, nc))
        frontier = new_frontier
    return len(frontier)


def solve_part_one(parsed: tuple[Grid, Point]) -> int:
    """Reachable plots after 64 steps."""
    grid, start = parsed
    return finite_reachable(grid, start, 64)


def solve_part_two(parsed: tuple[Grid, Point]) -> int:
    """Estimate reachable plots after 26,501,365 steps by extrapolation.

    This uses the puzzle input's square repeating grid and assumes counts at
    `size // 2 + k * size` already follow a quadratic for the first three k
    values. The target must share that remainder; arbitrary maps need not.
    """
    grid, start = parsed
    size = len(grid)
    base = size // 2
    targets = [base + size * i for i in range(3)]
    counts = [infinite_reachable(grid, start, t) for t in targets]
    n0, n1, n2 = counts
    a = (n2 - 2 * n1 + n0) // 2
    b = n1 - a - n0
    total_steps = 26_501_365
    k = (total_steps - base) // size
    return a * k * k + b * k + n0


type Data = tuple[Grid, Point]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=21, title="Step Counter")
