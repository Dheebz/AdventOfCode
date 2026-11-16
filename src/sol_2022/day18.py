"""Boiling Boulders -- Advent of Code 2022 Day 18."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from src.solution import Solution

Cube = tuple[int, int, int]


NEIGHBORS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def surface_area(cubes: set[Cube]) -> int:
    """Count exposed faces."""
    area = 0
    for x, y, z in cubes:
        for dx, dy, dz in NEIGHBORS:
            if (x + dx, y + dy, z + dz) not in cubes:
                area += 1
    return area


def exterior_surface(cubes: set[Cube]) -> int:
    """Count faces reachable from outside using flood fill."""
    min_x = min(x for x, _, _ in cubes) - 1
    max_x = max(x for x, _, _ in cubes) + 1
    min_y = min(y for _, y, _ in cubes) - 1
    max_y = max(y for _, y, _ in cubes) + 1
    min_z = min(z for _, _, z in cubes) - 1
    max_z = max(z for _, _, z in cubes) + 1

    start = (min_x, min_y, min_z)
    queue: deque[Cube] = deque([start])
    visited: set[Cube] = {start}
    area = 0

    while queue:
        x, y, z = queue.popleft()
        for dx, dy, dz in NEIGHBORS:
            nx, ny, nz = x + dx, y + dy, z + dz
            if not (
                min_x <= nx <= max_x and min_y <= ny <= max_y and min_z <= nz <= max_z
            ):
                continue
            neighbor = (nx, ny, nz)
            if neighbor in cubes:
                area += 1
            elif neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return area


type Data = set[Cube]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> set[Cube]:
        """Return set of cube coordinates."""
        cubes = set()
        for line in text.strip().splitlines():
            x_str, y_str, z_str = line.strip().split(",")
            cubes.add((int(x_str), int(y_str), int(z_str)))
        return cubes

    def part1(self, cubes: Iterable[Cube]) -> int:
        """Total exposed surface area."""
        return surface_area(set(cubes))

    def part2(self, cubes: Iterable[Cube]) -> int:
        """Exterior surface area ignoring trapped air pockets."""
        return exterior_surface(set(cubes))


solution = Puzzle(year=2022, day=18, title="Boiling Boulders")
