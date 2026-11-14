"""2015 Day 15: Science for Hungry People."""

import re
from collections.abc import Iterator
from math import prod

from src.solution import Solution

type Data = list[tuple[int, ...]]
PATTERN = re.compile(
    r"\w+: capacity (-?\d+), durability (-?\d+), flavor (-?\d+), "
    r"texture (-?\d+), calories (-?\d+)"
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        ingredients = []
        for number, line in enumerate(text.splitlines(), 1):
            match = PATTERN.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid ingredient")
            ingredients.append(tuple(map(int, match.groups())))
        if not ingredients:
            raise ValueError("no ingredients")
        return ingredients

    def best(self, data: Data, calories: int | None = None) -> int:
        def allocations(count: int, total: int) -> Iterator[tuple[int, ...]]:
            if count == 1:
                yield (total,)
            else:
                for amount in range(total + 1):
                    for rest in allocations(count - 1, total - amount):
                        yield (amount, *rest)

        best = 0
        for amounts in allocations(len(data), 100):
            totals = [
                sum(
                    amount * ingredient[i]
                    for amount, ingredient in zip(amounts, data, strict=True)
                )
                for i in range(5)
            ]
            if calories is None or totals[4] == calories:
                best = max(best, prod(max(0, total) for total in totals[:4]))
        return best

    def part1(self, data: Data) -> int:
        return self.best(data)

    def part2(self, data: Data) -> int:
        return self.best(data, 500)


solution = Puzzle(year=2015, day=15, title="Science for Hungry People")
