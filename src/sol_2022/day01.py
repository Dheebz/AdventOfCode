"""Calorie Counting -- Advent of Code 2022 Day 1."""

from __future__ import annotations

from src.solution import Solution

type Data = list[int]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[int]:
        """Return calories carried by each elf."""
        groups = text.strip().split("\n\n")
        return [
            sum(int(line) for line in group.splitlines()) for group in groups if group
        ]

    def part1(self, calories: list[int]) -> int:
        """Find the largest calorie total."""
        return max(calories)

    def part2(self, calories: list[int]) -> int:
        """Sum of the top three calorie totals."""
        return sum(sorted(calories, reverse=True)[:3])


solution = Puzzle(year=2022, day=1, title="Calorie Counting")
