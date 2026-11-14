"""Trick Shot -- Advent of Code 2021 Day 17."""

from __future__ import annotations

from src.solution import Solution

Target = tuple[int, int, int, int]  # x_min, x_max, y_min, y_max


def parse_input(raw: str) -> Target:
    """Parse the target area bounds from the input.

    Args:
        raw: Single line describing the target area.

    Returns:
        Tuple of (x_min, x_max, y_min, y_max).
    """
    raw = raw.strip().removeprefix("target area: ")
    x_part, y_part = raw.split(", ")
    x_min, x_max = (int(v) for v in x_part[2:].split(".."))
    y_min, y_max = (int(v) for v in y_part[2:].split(".."))
    return x_min, x_max, y_min, y_max


def solve_part_one(target: Target) -> int:
    """Compute the highest y position reachable while still hitting the target.

    The formula assumes the puzzle's target lies below the launch point.

    Args:
        target: Tuple describing the target area.

    Returns:
        Maximum achievable y coordinate on a successful trajectory.
    """
    _, _, y_min, _ = target
    vy = abs(y_min) - 1
    return vy * (vy + 1) // 2


def hits(target: Target, vx0: int, vy0: int) -> bool:
    """Determine whether an initial velocity hits the target.

    Args:
        target: Target bounds.
        vx0: Initial x velocity.
        vy0: Initial y velocity.

    Returns:
        True if the trajectory intersects the target region.
    """
    x_min, x_max, y_min, y_max = target
    x = y = 0
    vx = vx0
    vy = vy0
    while x <= x_max and y >= y_min:
        x += vx
        y += vy
        if x_min <= x <= x_max and y_min <= y <= y_max:
            return True
        if vx > 0:
            vx -= 1
        elif vx < 0:
            vx += 1
        vy -= 1
    return False


def solve_part_two(target: Target) -> int:
    """Count the initial velocities that reach the target.

    The search bounds assume the puzzle's target is right of and below the
    launch point; they do not cover arbitrary target placements.

    Args:
        target: Target bounds.

    Returns:
        Number of velocity pairs landing inside the target.
    """
    x_min, x_max, y_min, y_max = target
    count = 0
    for vx in range(1, x_max + 1):
        for vy in range(y_min, abs(y_min) + 1):
            if hits(target, vx, vy):
                count += 1
    return count


class Puzzle(Solution[Target]):
    def parse(self, text: str) -> Target:
        """Parse the target area bounds from the input."""
        return parse_input(text)

    def part1(self, data: Target) -> int:
        """Compute the highest y position reachable while still hitting the target."""
        return solve_part_one(data)

    def part2(self, data: Target) -> int:
        """Count the initial velocities that reach the target."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=17, title="Trick Shot")
