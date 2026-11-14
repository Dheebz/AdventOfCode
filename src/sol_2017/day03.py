"""2017 Day 3: Spiral Memory."""

from itertools import count
from math import isqrt

from src.solution import Solution


class Puzzle(Solution[int]):
    def parse(self, text: str) -> int:
        try:
            value = int(text.strip())
        except ValueError as error:
            raise ValueError("expected a positive integer") from error
        if value < 1:
            raise ValueError("expected a positive integer")
        return value

    def part1(self, data: int) -> int:
        if data == 1:
            return 0
        radius = (isqrt(data - 1) + 1) // 2
        side = radius * 2
        return radius + abs(((2 * radius + 1) ** 2 - data) % side - radius)

    def part2(self, data: int) -> int:
        values = {(0, 0): 1}
        x = y = 0
        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
        direction = 0
        for length in count(1):
            for _ in range(2):
                dx, dy = directions[direction % 4]
                for _ in range(length):
                    x, y = x + dx, y + dy
                    value = sum(
                        values.get((x + ox, y + oy), 0)
                        for ox in (-1, 0, 1)
                        for oy in (-1, 0, 1)
                    )
                    if value > data:
                        return value
                    values[x, y] = value
                direction += 1
        raise AssertionError("unreachable")


solution = Puzzle(year=2017, day=3, title="Spiral Memory")
