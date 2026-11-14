"""2017 Day 20: Particle Swarm."""

import re
from collections import defaultdict
from itertools import combinations
from math import isqrt

from src.solution import Solution

type Vector = tuple[int, int, int]
type Particle = tuple[Vector, Vector, Vector]
LINE = re.compile(
    r"p=<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>, "
    r"v=<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>, "
    r"a=<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>"
)


class Puzzle(Solution[list[Particle]]):
    def parse(self, text: str) -> list[Particle]:
        particles = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid particle")
            v = list(map(int, match.groups()))
            particles.append(
                ((v[0], v[1], v[2]), (v[3], v[4], v[5]), (v[6], v[7], v[8]))
            )
        if not particles:
            raise ValueError("no particles")
        return particles

    def part1(self, data: list[Particle]) -> int:
        def eventual(particle: Particle) -> tuple[int, int, int]:
            # Twice each coordinate is a*t^2 + (a + 2*v)*t + 2*p.
            # Once its sign stabilizes, summing signed coefficients yields the
            # eventual Manhattan-distance polynomial for lexicographic ranking.
            position, velocity, acceleration = particle
            result = [0, 0, 0]
            for p, v, a in zip(position, velocity, acceleration, strict=True):
                coefficients = (a, a + 2 * v, 2 * p)
                leading = next((value for value in coefficients if value), 0)
                sign = 1 if leading >= 0 else -1
                for i, value in enumerate(coefficients):
                    result[i] += sign * value
            return result[0], result[1], result[2]

        return min(range(len(data)), key=lambda i: eventual(data[i]))

    def roots(self, a: int, b: int, c: int) -> set[int] | None:
        """Solve an integer quadratic for nonnegative times.

        Returns:
            Integer roots, an empty set for no roots, or None when every time
            satisfies the equation.
        """
        if a == 0:
            if b == 0:
                return None if c == 0 else set()
            return {-c // b} if -c % b == 0 and -c // b >= 0 else set()
        discriminant = b * b - 4 * a * c
        if discriminant < 0 or isqrt(discriminant) ** 2 != discriminant:
            return set()
        root = isqrt(discriminant)
        return {
            n // (2 * a)
            for n in (-b + root, -b - root)
            if n % (2 * a) == 0 and n // (2 * a) >= 0
        }

    def collisions(self, a: Particle, b: Particle) -> set[int]:
        """Find times when both particles occupy the same position on all axes."""
        possibilities: set[int] | None = None
        for axis in range(3):
            p = a[0][axis] - b[0][axis]
            v = a[1][axis] - b[1][axis]
            acc = a[2][axis] - b[2][axis]
            roots = self.roots(acc, acc + 2 * v, 2 * p)
            if roots is not None:
                possibilities = (
                    roots if possibilities is None else possibilities & roots
                )
        return possibilities if possibilities is not None else {0}

    def part2(self, data: list[Particle]) -> int:
        events: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for i, j in combinations(range(len(data)), 2):
            for time in self.collisions(data[i], data[j]):
                events[time].append((i, j))
        alive = set(range(len(data)))
        # Remove all collisions at a time together so a multi-particle crash is
        # not affected by the order in which pairs were discovered.
        for time in sorted(events):
            remove = set()
            for i, j in events[time]:
                if i in alive and j in alive:
                    remove.update((i, j))
            alive -= remove
        return len(alive)


solution = Puzzle(year=2017, day=20, title="Particle Swarm")
