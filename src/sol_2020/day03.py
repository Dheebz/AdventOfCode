"""2020 Day 3: Toboggan Trajectory."""

from math import prod

from src.solution import Solution


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        rows = text.splitlines()
        if (
            not rows
            or not rows[0]
            or any(len(row) != len(rows[0]) or set(row) - {".", "#"} for row in rows)
        ):
            raise ValueError("expected a rectangular map")
        return rows

    def trees(self, data: list[str], right: int, down: int) -> int:
        return sum(
            data[y][(y // down * right) % len(data[0])] == "#"
            for y in range(down, len(data), down)
        )

    def part1(self, data: list[str]) -> int:
        return self.trees(data, 3, 1)

    def part2(self, data: list[str]) -> int:
        return prod(
            self.trees(data, right, down)
            for right, down in ((1, 1), (3, 1), (5, 1), (7, 1), (1, 2))
        )


solution = Puzzle(year=2020, day=3, title="Toboggan Trajectory")
