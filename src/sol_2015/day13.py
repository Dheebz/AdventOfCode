"""2015 Day 13: Knights of the Dinner Table."""

import re
from itertools import permutations

from src.solution import Solution

type Data = dict[tuple[str, str], int]
PATTERN = re.compile(
    r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\."
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        happiness: Data = {}
        for number, line in enumerate(text.splitlines(), 1):
            match = PATTERN.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid happiness statement")
            person, direction, amount, neighbor = match.groups()
            if person == neighbor or (person, neighbor) in happiness:
                raise ValueError(f"line {number}: duplicate or self relationship")
            happiness[person, neighbor] = int(amount) * (
                1 if direction == "gain" else -1
            )
        return happiness

    def best(self, data: Data, *, include_self: bool) -> int:
        people = {person for pair in data for person in pair}
        if not people:
            raise ValueError("no guests")
        for a in people:
            for b in people - {a}:
                if (a, b) not in data:
                    raise ValueError(f"missing relationship: {a} to {b}")
        # Rotating a circular arrangement changes no neighbor pairs, so fix
        # one guest to avoid enumerating equivalent rotations.
        anchor = min(people)
        others = people - {anchor}
        if include_self:
            others.add("")

        def score(a: str, b: str) -> int:
            return data.get((a, b), 0) + data.get((b, a), 0)

        return max(
            sum(score(a, b) for a, b in zip(order, order[1:] + order[:1], strict=True))
            for tail in permutations(others)
            for order in [(anchor, *tail)]
        )

    def part1(self, data: Data) -> int:
        return self.best(data, include_self=False)

    def part2(self, data: Data) -> int:
        return self.best(data, include_self=True)


solution = Puzzle(year=2015, day=13, title="Knights of the Dinner Table")
