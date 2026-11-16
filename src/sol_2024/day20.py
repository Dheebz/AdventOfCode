"""Advent of Code 2024 Day 20: Race Condition."""

from __future__ import annotations

from collections import deque

from src.solution import Solution

Point = tuple[int, int]


def parse_input(raw: str) -> tuple[list[str], Point, Point]:
    """Parse the racetrack map with start and end coordinates.

    Args:
        raw: Input maze string.

    Returns:
        Tuple of grid rows, start position, and end position.
    """
    grid = raw.strip().splitlines()
    start = end = (0, 0)
    for r, line in enumerate(grid):
        for c, ch in enumerate(line):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                end = (r, c)
    return grid, start, end


def bfs(grid: list[str], start: Point) -> dict[Point, int]:
    """Perform BFS from `start` over the track cells.

    Args:
        grid: Maze grid with walls as '#'.
        start: Starting coordinate.

    Returns:
        Mapping from reachable track cells to their shortest distance from `start`.
    """
    rows, cols = len(grid), len(grid[0])
    dist: dict[Point, int] = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] != "#"
                and (nr, nc) not in dist
            ):
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist


def count_cheats(
    grid: list[str], start: Point, end: Point, max_cheat: int, threshold: int
) -> int:
    """Count cheats saving `threshold` picoseconds in at most `max_cheat` steps.

    Distances from the start and end account for arbitrary track branches;
    during the cheat, the Manhattan distance is the shortest route through
    walls between the chosen endpoints.

    Args:
        grid: Maze grid.
        start: Start coordinate.
        end: End coordinate.
        max_cheat: Maximum number of cheating moves allowed.
        threshold: Minimum picoseconds saved to count.

    Returns:
        Number of cheats meeting the threshold.
    """
    dist_start = bfs(grid, start)
    dist_end = bfs(grid, end)
    base = dist_start[end]
    rows, cols = len(grid), len(grid[0])
    result = 0
    for r in range(rows):
        for c in range(cols):
            if (r, c) not in dist_start:
                continue
            for dr in range(-max_cheat, max_cheat + 1):
                rem = max_cheat - abs(dr)
                for dc in range(-rem, rem + 1):
                    if dr == 0 and dc == 0:
                        continue
                    cheat_len = abs(dr) + abs(dc)
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    if (nr, nc) not in dist_end:
                        continue
                    total = dist_start[(r, c)] + cheat_len + dist_end[(nr, nc)]
                    saved = base - total
                    if saved >= threshold:
                        result += 1
    return result


def solve_part_one(data: tuple[list[str], Point, Point]) -> int:
    """Count cheats that save at least 100 picoseconds when cheating for 2 moves.

    Args:
        data: Parsed grid, start, end.

    Returns:
        Number of qualifying cheats.
    """
    grid, start, end = data
    return count_cheats(grid, start, end, max_cheat=2, threshold=100)


def solve_part_two(data: tuple[list[str], Point, Point]) -> int:
    """Count cheats that save at least 100 picoseconds with up to 20 cheating moves.

    Args:
        data: Parsed grid, start, end.

    Returns:
        Number of qualifying cheats.
    """
    grid, start, end = data
    return count_cheats(grid, start, end, max_cheat=20, threshold=100)


class Puzzle(Solution[tuple[list[str], Point, Point]]):
    def parse(self, text: str) -> tuple[list[str], Point, Point]:
        return parse_input(text)

    def part1(self, data: tuple[list[str], Point, Point]) -> int:
        return solve_part_one(data)

    def part2(self, data: tuple[list[str], Point, Point]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=20, title="Race Condition")
