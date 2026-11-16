"""2018 Day 2: Inventory Management System."""

from collections import Counter
from itertools import combinations

from src.solution import Solution


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        ids = text.splitlines()
        if (
            not ids
            or not ids[0]
            or any(
                len(box) != len(ids[0])
                or not box.isascii()
                or not box.isalpha()
                or not box.islower()
                for box in ids
            )
        ):
            raise ValueError("expected equal-length lowercase box IDs")
        return ids

    def part1(self, data: list[str]) -> int:
        counts = [set(Counter(box).values()) for box in data]
        return sum(2 in count for count in counts) * sum(3 in count for count in counts)

    def part2(self, data: list[str]) -> str:
        matches = [
            "".join(a for a, b in zip(left, right, strict=True) if a == b)
            for left, right in combinations(data, 2)
            if sum(a != b for a, b in zip(left, right, strict=True)) == 1
        ]
        if len(matches) != 1:
            raise ValueError(f"expected one matching pair, found {len(matches)}")
        return matches[0]


solution = Puzzle(year=2018, day=2, title="Inventory Management System")
