"""2019 Day 10: Monitoring Station."""

import math
from collections import defaultdict

from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[set[Coordinate]]):
    def parse(self, text: str) -> set[Coordinate]:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0]) or set(line) - {".", "#"} for line in lines
            )
        ):
            raise ValueError("expected a rectangular asteroid map")
        asteroids = {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        }
        if not asteroids:
            raise ValueError("no asteroids")
        return asteroids

    def directions(self, data: set[Coordinate], station: Coordinate) -> set[Coordinate]:
        """Normalize displacement vectors so collinear asteroids share a ray."""
        directions = set()
        for x, y in data - {station}:
            dx, dy = x - station[0], y - station[1]
            divisor = math.gcd(dx, dy)
            directions.add((dx // divisor, dy // divisor))
        return directions

    def station(self, data: set[Coordinate]) -> Coordinate:
        return max(data, key=lambda point: len(self.directions(data, point)))

    def part1(self, data: set[Coordinate]) -> int:
        return len(self.directions(data, self.station(data)))

    def vaporized(self, data: set[Coordinate], number: int) -> Coordinate:
        station = self.station(data)
        rays: dict[Coordinate, list[tuple[int, Coordinate]]] = defaultdict(list)
        for x, y in data - {station}:
            dx, dy = x - station[0], y - station[1]
            divisor = math.gcd(dx, dy)
            rays[dx // divisor, dy // divisor].append((divisor, (x, y)))
        for ray in rays.values():
            ray.sort(reverse=True)
        # Screen Y increases downward; swapping atan2 arguments starts at up
        # and orders the rays clockwise as required by the laser sweep.
        directions = sorted(
            rays,
            key=lambda direction: (
                math.atan2(direction[0], -direction[1]) % (2 * math.pi)
            ),
        )
        removed = 0
        while any(rays.values()):
            for direction in directions:
                if rays[direction]:
                    _, point = rays[direction].pop()
                    removed += 1
                    if removed == number:
                        return point
        raise ValueError("not enough asteroids")

    def part2(self, data: set[Coordinate]) -> int:
        x, y = self.vaporized(data, 200)
        return x * 100 + y


solution = Puzzle(year=2019, day=10, title="Monitoring Station")
