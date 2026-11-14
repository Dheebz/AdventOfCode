"""2015 Day 25: Let It Snow."""

import re

from src.solution import Solution


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        match = re.search(r"row (\d+), column (\d+)", text)
        if not match or int(match[1]) < 1 or int(match[2]) < 1:
            raise ValueError("expected positive row and column")
        return int(match[1]), int(match[2])

    def part1(self, data: tuple[int, int]) -> int:
        row, column = data
        # Diagonal d starts after the triangular number of earlier cells;
        # within that diagonal the column is the one-based offset.
        diagonal = row + column - 1
        index = diagonal * (diagonal - 1) // 2 + column
        return 20151125 * pow(252533, index - 1, 33554393) % 33554393

    def part2(self, data: tuple[int, int]) -> None:
        return None


solution = Puzzle(year=2015, day=25, title="Let It Snow")
