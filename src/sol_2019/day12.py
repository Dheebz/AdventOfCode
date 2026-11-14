"""2019 Day 12: The N-Body Problem."""

import re
from itertools import combinations, count
from math import lcm

from src.solution import Solution

type Point = tuple[int, int, int]
LINE = re.compile(r"<x=(-?\d+), y=(-?\d+), z=(-?\d+)>")


class Puzzle(Solution[list[Point]]):
    def parse(self, text: str) -> list[Point]:
        positions = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid moon position")
            x, y, z = map(int, match.groups())
            positions.append((x, y, z))
        if not positions:
            raise ValueError("no moons")
        return positions

    def energy(self, data: list[Point], steps: int) -> int:
        positions = [list(point) for point in data]
        velocities = [[0, 0, 0] for _ in positions]
        for _ in range(steps):
            for a, b in combinations(range(len(positions)), 2):
                for axis in range(3):
                    change = (positions[a][axis] < positions[b][axis]) - (
                        positions[a][axis] > positions[b][axis]
                    )
                    velocities[a][axis] += change
                    velocities[b][axis] -= change
            for position, velocity in zip(positions, velocities, strict=True):
                for axis in range(3):
                    position[axis] += velocity[axis]
        return sum(
            sum(map(abs, position)) * sum(map(abs, velocity))
            for position, velocity in zip(positions, velocities, strict=True)
        )

    def period(self, data: list[Point]) -> int:
        """Find the full repeat period from the independent axis periods."""
        # Gravity updates each axis independently, so the complete state first
        # repeats when the three individual axis periods coincide.
        periods = []
        for axis in range(3):
            positions = [point[axis] for point in data]
            original = positions.copy()
            velocities = [0] * len(data)
            for step in count(1):
                for a, b in combinations(range(len(positions)), 2):
                    change = (positions[a] < positions[b]) - (
                        positions[a] > positions[b]
                    )
                    velocities[a] += change
                    velocities[b] -= change
                positions = [p + v for p, v in zip(positions, velocities, strict=True)]
                if positions == original and all(v == 0 for v in velocities):
                    periods.append(step)
                    break
        return lcm(*periods)

    def part1(self, data: list[Point]) -> int:
        return self.energy(data, 1000)

    def part2(self, data: list[Point]) -> int:
        return self.period(data)


solution = Puzzle(year=2019, day=12, title="The N-Body Problem")
