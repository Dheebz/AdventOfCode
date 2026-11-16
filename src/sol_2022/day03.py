"""Rucksack Reorganization -- Advent of Code 2022 Day 3."""

from __future__ import annotations

from collections.abc import Sequence

from src.solution import Solution


def priority(item: str) -> int:
    """Priority mapping for item types."""
    if "a" <= item <= "z":
        return ord(item) - ord("a") + 1
    return ord(item) - ord("A") + 27


type Data = list[str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[str]:
        """Return list of rucksack contents."""
        return [line for line in text.strip().splitlines() if line]

    def part1(self, rucksacks: Sequence[str]) -> int:
        """Sum priorities of item types appearing in both compartments."""
        total = 0
        for sack in rucksacks:
            half = len(sack) // 2
            common = set(sack[:half]) & set(sack[half:])
            total += priority(common.pop())
        return total

    def part2(self, rucksacks: Sequence[str]) -> int:
        """Sum priorities of group badges (common to each triple)."""
        total = 0
        for i in range(0, len(rucksacks), 3):
            group = rucksacks[i : i + 3]
            badge = set(group[0]) & set(group[1]) & set(group[2])
            total += priority(badge.pop())
        return total


solution = Puzzle(year=2022, day=3, title="Rucksack Reorganization")
