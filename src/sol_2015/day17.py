"""2015 Day 17: No Such Thing as Too Much."""

from collections import Counter
from itertools import combinations

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            containers = [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected integer container sizes") from error
        if any(size <= 0 for size in containers):
            raise ValueError("container sizes must be positive")
        return containers

    def counts(self, data: list[int], target: int) -> Counter[int]:
        return Counter(
            size
            for size in range(len(data) + 1)
            for group in combinations(data, size)
            if sum(group) == target
        )

    def part1(self, data: list[int]) -> int:
        return sum(self.counts(data, 150).values())

    def part2(self, data: list[int]) -> int:
        counts = self.counts(data, 150)
        return counts[min(counts)] if counts else 0


solution = Puzzle(year=2015, day=17, title="No Such Thing as Too Much")
