"""Advent of Code 2024 Day 14: Restroom Redoubt."""

from __future__ import annotations

from src.solution import Solution

Robot = tuple[int, int, int, int]

WIDTH = 101

HEIGHT = 103


def parse_input(raw: str) -> list[Robot]:
    """Parse the robot initial positions and velocities.

    Args:
        raw: Lines like ``position=<x,y> velocity=<dx,dy>``.

    Returns:
        List of tuples (x, y, dx, dy).
    """
    robots: list[Robot] = []
    for line in raw.strip().splitlines():
        pos_part, vel_part = line.split()
        x, y = [int(v) for v in pos_part.split("=")[1].split(",")]
        dx, dy = [int(v) for v in vel_part.split("=")[1].split(",")]
        robots.append((x, y, dx, dy))
    return robots


def simulate(robots: list[Robot], seconds: int) -> list[tuple[int, int]]:
    """Compute positions after a number of seconds with wraparound.

    Args:
        robots: List of (x, y, dx, dy) tuples.
        seconds: Number of seconds to simulate.

    Returns:
        List of (x, y) coordinates after time `seconds`.
    """
    positions: list[tuple[int, int]] = []
    for x, y, dx, dy in robots:
        nx = (x + dx * seconds) % WIDTH
        ny = (y + dy * seconds) % HEIGHT
        positions.append((nx, ny))
    return positions


def solve_part_one(robots: list[Robot]) -> int:
    """Compute the product of quadrant counts after 100 seconds.

    Args:
        robots: Parsed robot data.

    Returns:
        Product of counts of robots in each quadrant relative to center.
    """
    positions = simulate(robots, 100)
    mid_x = WIDTH // 2
    mid_y = HEIGHT // 2
    q = [0, 0, 0, 0]
    for x, y in positions:
        if x == mid_x or y == mid_y:
            continue
        idx = (y > mid_y) * 2 + (x > mid_x)
        q[idx] += 1
    return q[0] * q[1] * q[2] * q[3]


def bounding_area(positions: list[tuple[int, int]]) -> int:
    """Compute the bounding box area for the given positions.

    Args:
        positions: List of (x, y) coordinates.

    Returns:
        Area of the smallest axis-aligned rectangle enclosing all points.
    """
    xs = [p[0] for p in positions]
    ys = [p[1] for p in positions]
    return (max(xs) - min(xs) + 1) * (max(ys) - min(ys) + 1)


def solve_part_two(robots: list[Robot]) -> int:
    """Find the time with the most orthogonally adjacent robot pairs.

    Search one full repeat period: the tree forms a dense connected image,
    whereas the scattered configurations have relatively few neighbors.
    """
    if not robots:
        raise ValueError("expected at least one robot")
    best_time = 0
    best_score = -1
    for time in range(WIDTH * HEIGHT):
        positions = set(simulate(robots, time))
        score = sum(
            ((x + 1, y) in positions) + ((x, y + 1) in positions) for x, y in positions
        )
        if score > best_score:
            best_time, best_score = time, score
    return best_time


class Puzzle(Solution[list[Robot]]):
    def parse(self, text: str) -> list[Robot]:
        return parse_input(text)

    def part1(self, data: list[Robot]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[Robot]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=14, title="Restroom Redoubt")
