"""Advent of Code 2024 Day 02: Red-Nosed Reports."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[list[int]]:
    """Convert raw red-nosed reports into integer level sequences.

    Args:
        raw: Multiline input where each line contains whitespace-separated integers.

    Returns:
        List of level sequences for each report line.
    """
    return [[int(x) for x in line.split()] for line in raw.strip().splitlines()]


def is_safe(levels: list[int]) -> bool:
    """Determine whether a level sequence is strictly monotonic and within jump limits.

    Args:
        levels: Ordered list of level readings for a single report.

    Returns:
        True if the sequence increases or decreases strictly and every adjacent
        difference is between 1 and 3, otherwise False.
    """
    if len(levels) < 2:
        return True
    diffs = [b - a for a, b in zip(levels, levels[1:], strict=False)]
    increasing = all(d > 0 for d in diffs)
    decreasing = all(d < 0 for d in diffs)
    if not (increasing or decreasing):
        return False
    return all(1 <= abs(d) <= 3 for d in diffs)


def safe_with_dampener(levels: list[int]) -> bool:
    """Allow one removal to make a sequence safe using a dampener.

    Args:
        levels: Original level readings sequence.

    Returns:
        True if either the original sequence is safe or removing one element
        results in a safe sequence.
    """
    if is_safe(levels):
        return True
    for idx in range(len(levels)):
        candidate = levels[:idx] + levels[idx + 1 :]
        if is_safe(candidate):
            return True
    return False


def solve_part_one(reports: list[list[int]]) -> int:
    """Count reports that are inherently safe.

    Args:
        reports: List of level sequences.

    Returns:
        Number of sequences satisfying the safety criteria without removal.
    """
    return sum(1 for levels in reports if is_safe(levels))


def solve_part_two(reports: list[list[int]]) -> int:
    """Count reports that can be made safe when a single read is dropped.

    Args:
        reports: List of level sequences.

    Returns:
        Number of sequences that become safe via a dampener.
    """
    return sum(1 for levels in reports if safe_with_dampener(levels))


class Puzzle(Solution[list[list[int]]]):
    def parse(self, text: str) -> list[list[int]]:
        return parse_input(text)

    def part1(self, data: list[list[int]]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[list[int]]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=2, title="Red-Nosed Reports")
