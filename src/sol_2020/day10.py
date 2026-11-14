"""2020 Day 10: Adapter Array."""

from collections import Counter

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            adapters = [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected integer adapter ratings") from error
        if (
            not adapters
            or len(set(adapters)) != len(adapters)
            or any(value <= 0 for value in adapters)
        ):
            raise ValueError("expected unique positive ratings")
        return sorted(adapters)

    def part1(self, data: list[int]) -> int:
        chain = [0, *data, data[-1] + 3]
        differences = Counter(b - a for a, b in zip(chain, chain[1:], strict=False))
        if any(value not in (1, 2, 3) for value in differences):
            raise ValueError("adapter chain has an invalid gap")
        return differences[1] * differences[3]

    def part2(self, data: list[int]) -> int:
        ways = {0: 1}
        for rating in data:
            ways[rating] = sum(ways.get(rating - diff, 0) for diff in (1, 2, 3))
        return ways[data[-1]]


solution = Puzzle(year=2020, day=10, title="Adapter Array")
