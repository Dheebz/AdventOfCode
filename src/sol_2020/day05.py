"""2020 Day 5: Binary Boarding."""

import re

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        seats = []
        for number, line in enumerate(text.splitlines(), 1):
            if not re.fullmatch(r"[FB]{7}[LR]{3}", line):
                raise ValueError(f"line {number}: invalid boarding pass")
            seats.append(int(line.translate(str.maketrans("FBLR", "0101")), 2))
        if not seats or len(seats) != len(set(seats)):
            raise ValueError("expected unique boarding passes")
        return seats

    def part1(self, data: list[int]) -> int:
        return max(data)

    def part2(self, data: list[int]) -> int:
        seats = set(data)
        missing = [
            seat
            for seat in range(min(seats) + 1, max(seats))
            if seat not in seats and seat - 1 in seats and seat + 1 in seats
        ]
        if len(missing) != 1:
            raise ValueError("expected one missing seat with occupied neighbors")
        return missing[0]


solution = Puzzle(year=2020, day=5, title="Binary Boarding")
