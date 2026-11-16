"""2023 Day 17: Clumsy Crucible."""

from __future__ import annotations

import heapq

from src.solution import Solution

Grid = list[list[int]]

State = tuple[int, int, int, int, int]


def parse_input(raw: str) -> Grid:
    """Return grid of heat losses."""
    return [[int(ch) for ch in line.strip()] for line in raw.strip().splitlines()]


def min_heat(grid: Grid, min_run: int, max_run: int) -> int:
    """Find the lowest heat loss subject to straight-run constraints.

    Direction and current run length are part of each Dijkstra state: reaching
    the same cell with a different heading can allow different future moves.
    """
    rows, cols = len(grid), len(grid[0])
    target = (rows - 1, cols - 1)
    heap: list[tuple[int, int, int, int, int, int]] = []
    heapq.heappush(heap, (0, 0, 0, 0, 0, 0))  # cost, r, c, dr, dc, run
    best: dict[tuple[int, int, int, int, int], int] = {}
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while heap:
        cost, r, c, dr, dc, run = heapq.heappop(heap)
        if (r, c) == target and run >= min_run:
            return cost
        key = (r, c, dr, dc, run)
        if best.get(key, 1_000_000_000) < cost:
            continue
        for ndy, ndx in directions:
            if (ndy, ndx) == (-dr, -dc) and run > 0:
                continue
            if (ndy, ndx) == (dr, dc):
                if run >= max_run:
                    continue
                nrun = run + 1
            else:
                if run != 0 and run < min_run:
                    continue
                nrun = 1
            nr, nc = r + ndy, c + ndx
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            ncost = cost + grid[nr][nc]
            nkey = (nr, nc, ndy, ndx, nrun)
            if ncost < best.get(nkey, 1_000_000_000):
                best[nkey] = ncost
                heapq.heappush(heap, (ncost, nr, nc, ndy, ndx, nrun))
    raise ValueError("Path not found")


def solve_part_one(grid: Grid) -> int:
    """Minimum heat loss with 1-3 steps constraint."""
    return min_heat(grid, 1, 3)


def solve_part_two(grid: Grid) -> int:
    """Minimum heat loss with 4-10 steps constraint."""
    return min_heat(grid, 4, 10)


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=17, title="Clumsy Crucible")
