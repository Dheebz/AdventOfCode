"""Advent of Code 2024 Day 18: RAM Run."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from src.solution import Solution

Point = tuple[int, int]

GRID_SIZE = 71


def parse_input(raw: str) -> list[Point]:
    """Parse the falling bytes into coordinate pairs.

    Args:
        raw: Input containing lines of ``X,Y`` coordinates.

    Returns:
        List of points in the order the bytes fall.
    """
    coords: list[Point] = []
    for line in raw.strip().splitlines():
        x_str, y_str = line.split(",")
        coords.append((int(x_str), int(y_str)))
    return coords


def neighbors(x: int, y: int) -> Iterable[Point]:
    """Yield in-bounds adjacent cells.

    Args:
        x: Current x coordinate.
        y: Current y coordinate.

    Yields:
        Neighboring coordinates within the grid.
    """
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE:
            yield nx, ny


def shortest_path(blocked: set[Point]) -> int | None:
    """Find the shortest path from start to exit avoiding blocked cells.

    Args:
        blocked: Set of coordinates that are corrupted.

    Returns:
        Number of steps in the shortest path or `None` if blocked.
    """
    start = (0, 0)
    end = (GRID_SIZE - 1, GRID_SIZE - 1)
    if start in blocked or end in blocked:
        return None
    queue = deque([(start[0], start[1], 0)])
    seen = {start}
    while queue:
        x, y, dist = queue.popleft()
        if (x, y) == end:
            return dist
        for nx, ny in neighbors(x, y):
            if (nx, ny) not in blocked and (nx, ny) not in seen:
                seen.add((nx, ny))
                queue.append((nx, ny, dist + 1))
    return None


def solve_part_one(coords: list[Point]) -> int:
    """Determine the shortest path length after the first kilobyte lands.

    Args:
        coords: Falling byte coordinates in arrival order.

    Returns:
        Length of the shortest path or raises if none exists.
    """
    blocked = set(coords[:1024])
    path_len = shortest_path(blocked)
    if path_len is None:
        raise ValueError("No path after 1024 bytes")
    return path_len


def first_blocking_byte(coords: list[Point]) -> Point:
    """Binary search for the first byte that cuts off the path.

    Reachability is monotonic as bytes are added. This assumes at least one
    byte eventually blocks the path; otherwise indexing the result fails.

    Args:
        coords: Ordered byte arrivals.

    Returns:
        Coordinate of the byte that first prevents reaching the exit.
    """
    low, high = 0, len(coords)
    while low < high:
        mid = (low + high) // 2
        blocked = set(coords[: mid + 1])
        if shortest_path(blocked) is None:
            high = mid
        else:
            low = mid + 1
    return coords[low]


def solve_part_two(coords: list[Point]) -> str:
    """Determine when the exit becomes unreachable.

    Args:
        coords: Falling byte coordinates in order.

    Returns:
        Coordinates of the blocking byte formatted as ``x,y``.
    """
    x, y = first_blocking_byte(coords)
    return f"{x},{y}"


class Puzzle(Solution[list[Point]]):
    def parse(self, text: str) -> list[Point]:
        return parse_input(text)

    def part1(self, data: list[Point]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[Point]) -> str:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=18, title="RAM Run")
