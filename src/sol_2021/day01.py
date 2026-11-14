"""Sonar Sweep -- Advent of Code 2021 Day 1."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[int]:
    """Return list of depth readings."""
    return [int(line) for line in raw.strip().splitlines() if line.strip()]


def count_increases(values: list[int], window: int = 1) -> int:
    """Count times sum of window increases."""
    increases = 0
    for i in range(window, len(values)):
        if sum(values[i - window + 1 : i + 1]) > sum(values[i - window : i]):
            increases += 1
    return increases


def solve_part_one(values: list[int]) -> int:
    """Single-measurement increases."""
    increases = 0
    for previous, current in zip(values, values[1:], strict=False):
        if current > previous:
            increases += 1
    return increases


def solve_part_two(values: list[int]) -> int:
    """Sliding window of three increases."""
    return count_increases(values, window=3)


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        """Return list of depth readings."""
        return parse_input(text)

    def part1(self, data: list[int]) -> int:
        """Single-measurement increases."""
        return solve_part_one(data)

    def part2(self, data: list[int]) -> int:
        """Sliding window of three increases."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=1, title="Sonar Sweep")
