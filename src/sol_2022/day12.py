"""Hill Climbing Algorithm -- Advent of Code 2022 Day 12."""

from __future__ import annotations

from collections import deque

from src.solution import Solution

Grid = list[list[int]]
Point = tuple[int, int]


def bfs(grid: Grid, end: Point) -> dict[Point, int]:
    """Reverse BFS from end to every reachable cell."""
    rows, cols = len(grid), len(grid[0])
    dist: dict[Point, int] = {end: 0}
    queue: deque[Point] = deque([end])
    while queue:
        r, c = queue.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if (nr, nc) in dist:
                continue
            # The reverse step may descend by at most one.
            if grid[nr][nc] >= grid[r][c] - 1:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist


type Data = tuple[Grid, Point, Point]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> tuple[Grid, Point, Point]:
        """Return grid heights plus start and end coordinates."""
        grid: Grid = []
        start = end = (-1, -1)
        for r, line in enumerate(text.strip().splitlines()):
            row: list[int] = []
            for c, ch in enumerate(line.strip()):
                if ch == "S":
                    start = (r, c)
                    row.append(0)
                elif ch == "E":
                    end = (r, c)
                    row.append(25)
                else:
                    row.append(ord(ch) - ord("a"))
            grid.append(row)
        return grid, start, end

    def part1(self, parsed: tuple[Grid, Point, Point]) -> int:
        """Shortest path from S to E."""
        grid, start, end = parsed
        dist = bfs(grid, end)
        return dist[start]

    def part2(self, parsed: tuple[Grid, Point, Point]) -> int:
        """Shortest path from any height 'a' to E."""
        grid, _, end = parsed
        dist = bfs(grid, end)
        return min(distance for (r, c), distance in dist.items() if grid[r][c] == 0)


solution = Puzzle(year=2022, day=12, title="Hill Climbing Algorithm")
