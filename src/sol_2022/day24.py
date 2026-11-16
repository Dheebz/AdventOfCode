"""Blizzard Basin -- Advent of Code 2022 Day 24."""

from __future__ import annotations

from collections import deque
from functools import cache
from math import lcm

from src.solution import Solution

Point = tuple[int, int]
Blizzard = tuple[int, int, str]


def blizzard_positions(
    blizzards: list[Blizzard], width: int, height: int, time: int
) -> set[Point]:
    """Compute which positions are blocked by blizzards at the given minute.

    Args:
        blizzards: List of initial blizzard states.
        width: Width of the map grid.
        height: Height of the map grid.
        time: Minute offset to evaluate.

    Returns:
        Set of coordinates currently occupied by blizzards.
    """
    positions = set()
    for x, y, d in blizzards:
        if d == ">":
            nx = 1 + ((x - 1 + time) % (width - 2))
            ny = y
        elif d == "<":
            nx = 1 + ((x - 1 - time) % (width - 2))
            ny = y
        elif d == "^":
            nx = x
            ny = 1 + ((y - 1 - time) % (height - 2))
        else:  # "v"
            nx = x
            ny = 1 + ((y - 1 + time) % (height - 2))
        positions.add((nx, ny))
    return positions


def traverse(
    blizzards: list[Blizzard],
    width: int,
    height: int,
    start: Point,
    goal: Point,
    start_time: int,
) -> int:
    """Find the earliest minute to reach the goal while avoiding blizzards.

    Args:
        blizzards: List of initial blizzard definitions.
        width: Width of the map grid.
        height: Height of the map grid.
        start: Starting coordinate to begin traversal.
        goal: Coordinate that needs to be reached.
        start_time: Minute offset from which traversal begins.

    Returns:
        Earliest minute at which the goal can be reached.
    """
    # Both horizontal and vertical blizzard patterns repeat after this many
    # minutes. Position plus time modulo period is therefore a complete state.
    period = lcm(width - 2, height - 2)

    @cache
    def blocked_at(minute: int) -> set[Point]:
        return blizzard_positions(blizzards, width, height, minute)

    queue: deque[tuple[int, Point]] = deque([(start_time, start)])
    seen = {(start_time % period, start)}

    while queue:
        time, (x, y) = queue.popleft()
        next_time = time + 1
        blocked = blocked_at(next_time % period)
        for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = x + dx, y + dy
            if (nx, ny) == goal:
                return next_time
            if (nx, ny) == start or (1 <= nx < width - 1 and 1 <= ny < height - 1):
                if (nx, ny) not in blocked:
                    key = (next_time % period, (nx, ny))
                    if key not in seen:
                        seen.add(key)
                        queue.append((next_time, (nx, ny)))
    raise ValueError("Path not found")


type Data = tuple[list[str], list[Blizzard], Point, Point]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> tuple[list[str], list[Blizzard], Point, Point]:
        """Extract the map and blizzard start positions.

        Args:
            text: Puzzle text containing the valley map and blizzard markers.

        Returns:
            Grid lines, blizzards, start, and end points.
        """
        lines = text.strip().splitlines()
        height = len(lines)
        blizzards: list[Blizzard] = []
        for y, line in enumerate(lines):
            for x, ch in enumerate(line):
                if ch in "<>^v":
                    blizzards.append((x, y, ch))
        start = (lines[0].index("."), 0)
        end = (lines[-1].index("."), height - 1)
        return lines, blizzards, start, end

    def part1(self, parsed: tuple[list[str], list[Blizzard], Point, Point]) -> int:
        """Determine how long it takes to reach the goal once.

        Args:
            parsed: Tuple returned by `parse`.

        Returns:
            Fewest minutes required to reach the goal from the start.
        """
        grid, blizzards, start, end = parsed
        return traverse(blizzards, len(grid[0]), len(grid), start, end, 0)

    def part2(self, parsed: tuple[list[str], list[Blizzard], Point, Point]) -> int:
        """Compute the total time for the complete round trip start->end->start->end.

        Args:
            parsed: Tuple returned by `parse`.

        Returns:
            Minutes needed to traverse there, back, and there again.
        """
        grid, blizzards, start, end = parsed
        first = traverse(blizzards, len(grid[0]), len(grid), start, end, 0)
        back = traverse(blizzards, len(grid[0]), len(grid), end, start, first)
        final = traverse(blizzards, len(grid[0]), len(grid), start, end, back)
        return final


solution = Puzzle(year=2022, day=24, title="Blizzard Basin")
