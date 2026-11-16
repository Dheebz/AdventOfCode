"""2018 Day 3: No Matter How You Slice It."""

import re
from collections import Counter

from src.solution import Solution

type Claim = tuple[int, int, int, int, int]
LINE = re.compile(r"#(\d+) @ (\d+),(\d+): (\d+)x(\d+)")


class Puzzle(Solution[list[Claim]]):
    def parse(self, text: str) -> list[Claim]:
        claims = []
        ids = set()
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid claim")
            ident, x, y, width, height = map(int, match.groups())
            if ident in ids or width < 1 or height < 1:
                raise ValueError(f"line {number}: duplicate ID or empty claim")
            ids.add(ident)
            claims.append((ident, x, y, width, height))
        return claims

    def counts(self, data: list[Claim]) -> Counter[tuple[int, int]]:
        return Counter(
            (x, y)
            for _, left, top, width, height in data
            for x in range(left, left + width)
            for y in range(top, top + height)
        )

    def part1(self, data: list[Claim]) -> int:
        return sum(value > 1 for value in self.counts(data).values())

    def part2(self, data: list[Claim]) -> int:
        counts = self.counts(data)
        matches = [
            ident
            for ident, left, top, width, height in data
            if all(
                counts[x, y] == 1
                for x in range(left, left + width)
                for y in range(top, top + height)
            )
        ]
        if len(matches) != 1:
            raise ValueError(f"expected one intact claim, found {len(matches)}")
        return matches[0]


solution = Puzzle(year=2018, day=3, title="No Matter How You Slice It")
