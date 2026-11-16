"""Advent of Code 2024 Day 01: Historian Hysteria."""

from __future__ import annotations

from collections import Counter

from src.solution import Solution

Data = tuple[list[int], list[int]]


def parse_input(raw: str) -> Data:
    """Parse historian readings into left/right sequences.

    Args:
        raw: Multi-line input where each line contains two signed integers.

    Returns:
        Tuple with the left-hand readings list as the first element and the
        right-hand readings list as the second element.
    """
    left: list[int] = []
    right: list[int] = []
    for line in raw.strip().splitlines():
        a, b = line.split()
        left.append(int(a))
        right.append(int(b))
    return left, right


def solve_part_one(data: Data) -> int:
    """Compute the total paired difference of the readings.

    Args:
        data: Tuple containing left and right sequences returned by `parse_input`.

    Returns:
        Sum of absolute differences between sorted left/right pairs.
    """
    left, right = data
    left_sorted = sorted(left)
    right_sorted = sorted(right)
    return sum(abs(a - b) for a, b in zip(left_sorted, right_sorted, strict=False))


def solve_part_two(data: Data) -> int:
    """Count how often a right value matches left entries.

    Args:
        data: Tuple containing left and right sequences returned by `parse_input`.

    Returns:
        Total occurrences where a left value equals some right value, weighted by
        how many times that right value appears.
    """
    left, right = data
    right_counts = Counter(right)
    return sum(value * right_counts[value] for value in left)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=1, title="Historian Hysteria")
