"""2020 Day 1: Report Repair."""

from itertools import combinations
from math import prod

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            return [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected integer expenses") from error

    def expense(self, data: list[int], size: int) -> int:
        for items in combinations(data, size):
            if sum(items) == 2020:
                return prod(items)
        raise ValueError("no matching expense entries")

    def part1(self, data: list[int]) -> int:
        return self.expense(data, 2)

    def part2(self, data: list[int]) -> int:
        return self.expense(data, 3)


solution = Puzzle(year=2020, day=1, title="Report Repair")
