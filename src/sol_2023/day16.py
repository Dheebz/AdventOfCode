"""2023 Day 16: The Floor Will Be Lava."""

from __future__ import annotations

from collections import deque

from src.solution import Solution

Grid = list[str]

State = tuple[int, int, int, int]


def parse_input(raw: str) -> Grid:
    """Return contraption grid."""
    return raw.strip().splitlines()


def energize(grid: Grid, start: State) -> int:
    """Return count of energized tiles from starting beam."""
    rows, cols = len(grid), len(grid[0])
    visited: set[State] = set()
    energized: set[tuple[int, int]] = set()
    queue = deque([start])
    while queue:
        r, c, dr, dc = queue.popleft()
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            continue
        state = (nr, nc, dr, dc)
        if state in visited:
            continue
        visited.add(state)
        energized.add((nr, nc))
        ch = grid[nr][nc]
        if ch == ".":
            queue.append((nr, nc, dr, dc))
        elif ch == "/":
            queue.append((nr, nc, -dc, -dr))
        elif ch == "\\":
            queue.append((nr, nc, dc, dr))
        elif ch == "|":
            if dc != 0:
                queue.append((nr, nc, -1, 0))
                queue.append((nr, nc, 1, 0))
            else:
                queue.append((nr, nc, dr, dc))
        elif ch == "-":
            if dr != 0:
                queue.append((nr, nc, 0, -1))
                queue.append((nr, nc, 0, 1))
            else:
                queue.append((nr, nc, dr, dc))
    return len(energized)


def solve_part_one(grid: Grid) -> int:
    """Energized tiles from the default start."""
    return energize(grid, (0, -1, 0, 1))


def solve_part_two(grid: Grid) -> int:
    """Maximum energized tiles from any edge start."""
    rows, cols = len(grid), len(grid[0])
    best = 0
    for r in range(rows):
        best = max(best, energize(grid, (r, -1, 0, 1)))
        best = max(best, energize(grid, (r, cols, 0, -1)))
    for c in range(cols):
        best = max(best, energize(grid, (-1, c, 1, 0)))
        best = max(best, energize(grid, (rows, c, -1, 0)))
    return best


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=16, title="The Floor Will Be Lava")
