"""Advent of Code 2024 Day 19: Linen Layout."""

from __future__ import annotations

from functools import cache

from src.solution import Solution


def parse_input(raw: str) -> tuple[list[str], list[str]]:
    """Parse towel patterns and desired designs from the puzzle input.

    Args:
        raw: Input text where patterns and designs are separated by a blank line.

    Returns:
        Tuple of (patterns list, designs list).
    """
    patterns_part, designs_part = raw.strip().split("\n\n")
    patterns = [p.strip() for p in patterns_part.split(",")]
    designs = designs_part.splitlines()
    return patterns, designs


def count_arrangements(patterns: list[str], design: str) -> int:
    """Count how many ways `design` can be built using available `patterns`.

    Args:
        patterns: List of towel stripe patterns.
        design: Desired design string.

    Returns:
        Number of arrangements that cover `design`.
    """

    @cache
    def ways(idx: int) -> int:
        if idx == len(design):
            return 1
        total = 0
        for pat in patterns:
            if design.startswith(pat, idx):
                total += ways(idx + len(pat))
        return total

    return ways(0)


def solve_part_one(data: tuple[list[str], list[str]]) -> int:
    """Count designs that are possible to create.

    Args:
        data: Tuple containing patterns and desired designs from `parse_input`.

    Returns:
        Number of designs with at least one valid arrangement.
    """
    patterns, designs = data
    return sum(1 for design in designs if count_arrangements(patterns, design) > 0)


def solve_part_two(data: tuple[list[str], list[str]]) -> int:
    """Sum every possible arrangement for each design.

    Args:
        data: Tuple containing patterns and desired designs from `parse_input`.

    Returns:
        Total number of arrangements across all designs.
    """
    patterns, designs = data
    return sum(count_arrangements(patterns, design) for design in designs)


class Puzzle(Solution[tuple[list[str], list[str]]]):
    def parse(self, text: str) -> tuple[list[str], list[str]]:
        return parse_input(text)

    def part1(self, data: tuple[list[str], list[str]]) -> int:
        return solve_part_one(data)

    def part2(self, data: tuple[list[str], list[str]]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=19, title="Linen Layout")
