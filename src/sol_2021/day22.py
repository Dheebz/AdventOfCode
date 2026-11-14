"""Reactor Reboot -- Advent of Code 2021 Day 22."""

from __future__ import annotations

from src.solution import Solution

Cube = tuple[int, int, int, int, int, int]  # x1, x2, y1, y2, z1, z2 inclusive
Step = tuple[bool, Cube]


def parse_input(raw: str) -> list[Step]:
    """Parse reboot steps into structured cube operations.

    Args:
        raw: Lines describing ``on/off`` steps with ranges.

    Returns:
        List of tuples containing the boolean action and cube bounds.
    """
    steps: list[Step] = []
    for line in raw.strip().splitlines():
        status, rest = line.split()
        on = status == "on"
        coords = []
        for part in rest.split(","):
            start, end = part[2:].split("..")
            coords.append((int(start), int(end)))
        cube = (
            coords[0][0],
            coords[0][1],
            coords[1][0],
            coords[1][1],
            coords[2][0],
            coords[2][1],
        )
        steps.append((on, cube))
    return steps


def intersect(a: Cube, b: Cube) -> Cube | None:
    """Compute the intersection of two axis-aligned cubes.

    Args:
        a: First cube.
        b: Second cube.

    Returns:
        Intersection cube if cubes overlap, otherwise None.
    """
    x1 = max(a[0], b[0])
    x2 = min(a[1], b[1])
    y1 = max(a[2], b[2])
    y2 = min(a[3], b[3])
    z1 = max(a[4], b[4])
    z2 = min(a[5], b[5])
    if x1 <= x2 and y1 <= y2 and z1 <= z2:
        return (x1, x2, y1, y2, z1, z2)
    return None


def volume(cube: Cube) -> int:
    """Compute the volume of an axis-aligned cube.

    Args:
        cube: Cube bounds.

    Returns:
        Integer volume of the cube.
    """
    return (cube[1] - cube[0] + 1) * (cube[3] - cube[2] + 1) * (cube[5] - cube[4] + 1)


def reboot(steps: list[Step]) -> int:
    """Apply a sequence of reboot steps using inclusion-exclusion.

    Args:
        steps: List of ``(on, cube)`` actions.

    Returns:
        Total number of cubes that are on after all steps.
    """
    cubes: list[tuple[Cube, int]] = []  # cube with sign
    for on, cube in steps:
        updates: list[tuple[Cube, int]] = []
        # Negating each intersection cancels the contribution already counted
        # there; adding the new cube itself is needed only for an 'on' step.
        for existing, sign in cubes:
            inter = intersect(existing, cube)
            if inter:
                updates.append((inter, -sign))
        if on:
            updates.append((cube, 1))
        cubes.extend(updates)
    return sum(volume(c) * sign for c, sign in cubes)


def limit_steps(steps: list[Step], bound: int = 50) -> list[Step]:
    """Restrict steps to the initialization region.

    Args:
        steps: All reboot steps.
        bound: Distance bounds for x, y, and z.

    Returns:
        Filtered list of steps whose cubes intersect the bound.
    """
    limited = []
    for on, cube in steps:
        x1, x2, y1, y2, z1, z2 = cube
        if (
            x1 > bound
            or x2 < -bound
            or y1 > bound
            or y2 < -bound
            or z1 > bound
            or z2 < -bound
        ):
            continue
        x1 = max(x1, -bound)
        x2 = min(x2, bound)
        y1 = max(y1, -bound)
        y2 = min(y2, bound)
        z1 = max(z1, -bound)
        z2 = min(z2, bound)
        limited.append((on, (x1, x2, y1, y2, z1, z2)))
    return limited


def solve_part_one(steps: list[Step]) -> int:
    """Count cubes turned on within the initialization region.

    Args:
        steps: All reboot steps.

    Returns:
        Number of lit cubes after applying the initialization steps.
    """
    return reboot(limit_steps(steps))


def solve_part_two(steps: list[Step]) -> int:
    """Count cubes turned on after applying all reboot steps.

    Args:
        steps: All reboot steps.

    Returns:
        Number of lit cubes after executing every step.
    """
    return reboot(steps)


class Puzzle(Solution[list[Step]]):
    def parse(self, text: str) -> list[Step]:
        """Parse reboot steps into structured cube operations."""
        return parse_input(text)

    def part1(self, data: list[Step]) -> int:
        """Count cubes turned on within the initialization region."""
        return solve_part_one(data)

    def part2(self, data: list[Step]) -> int:
        """Count cubes turned on after applying all reboot steps."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=22, title="Reactor Reboot")
