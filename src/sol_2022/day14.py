"""Regolith Reservoir -- Advent of Code 2022 Day 14."""

from __future__ import annotations

from collections.abc import Iterable

from src.solution import Solution

Point = tuple[int, int]


def drop_sand(rocks: set[Point], floor: int | None) -> int:
    """Simulate sand until it falls into the abyss or fills the cave.

    Args:
        rocks: Set of coordinates already occupied by rock.
        floor: Y level of the artificial floor, or None for no floor.

    Returns:
        Number of sand grains that come to rest.
    """
    occupied = set(rocks)
    max_y = max(y for _, y in rocks)
    count = 0
    source = (500, 0)

    while True:
        if source in occupied:
            break
        x, y = source
        while True:
            if floor is None and y > max_y:
                return count
            if floor is not None and y + 1 == floor:
                occupied.add((x, y))
                count += 1
                break
            if (x, y + 1) not in occupied:
                y += 1
                continue
            if (x - 1, y + 1) not in occupied:
                x -= 1
                y += 1
                continue
            if (x + 1, y + 1) not in occupied:
                x += 1
                y += 1
                continue
            occupied.add((x, y))
            count += 1
            break
    return count


type Data = set[Point]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> set[Point]:
        """Extract rock coordinates from the wall drawing.

        Args:
            text: Input lines describing rock segments.

        Returns:
            Set of rock coordinates that block sand.
        """
        rocks: set[Point] = set()
        for line in text.strip().splitlines():
            points = []
            for part in line.split(" -> "):
                x_str, y_str = part.split(",")
                points.append((int(x_str), int(y_str)))
            for (x1, y1), (x2, y2) in zip(points, points[1:], strict=False):
                if x1 == x2:
                    step = 1 if y2 > y1 else -1
                    for y in range(y1, y2 + step, step):
                        rocks.add((x1, y))
                else:
                    step = 1 if x2 > x1 else -1
                    for x in range(x1, x2 + step, step):
                        rocks.add((x, y1))
        return rocks

    def part1(self, rocks: Iterable[Point]) -> int:
        """Count how much sand settles before anything falls into the void.

        Args:
            rocks: Iterable of initial rock positions.

        Returns:
            Number of grains that come to rest before one falls off the pit.
        """
        return drop_sand(set(rocks), floor=None)

    def part2(self, rocks: Iterable[Point]) -> int:
        """Count how much sand settles once a floor is added.

        Args:
            rocks: Iterable of initial rock positions.

        Returns:
            Number of grains that come to rest until the source is blocked.
        """
        max_y = max(y for _, y in rocks)
        return drop_sand(set(rocks), floor=max_y + 2)


solution = Puzzle(year=2022, day=14, title="Regolith Reservoir")
