"""Advent of Code 2024 Day 11: Plutonian Pebbles."""

from __future__ import annotations

from functools import cache

from src.solution import Solution


def parse_input(raw: str) -> list[int]:
    """Parse the stone line into integers.

    Args:
        raw: Input string listing stone values separated by whitespace.

    Returns:
        List of initial stone values.
    """
    return [int(x) for x in raw.strip().split()]


@cache
def count_stones(value: int, blinks: int) -> int:
    """Recursively count stones after a number of blinks, caching intermediate totals.

    Args:
        value: Current stone value.
        blinks: Remaining blink steps to simulate.

    Returns:
        Total number of stones derived from this value after `blinks` steps.
    """
    if blinks == 0:
        return 1
    if value == 0:
        return count_stones(1, blinks - 1)
    s = str(value)
    if len(s) % 2 == 0:
        mid = len(s) // 2
        left = int(s[:mid])
        right = int(s[mid:])
        return count_stones(left, blinks - 1) + count_stones(right, blinks - 1)
    return count_stones(value * 2024, blinks - 1)


def total_after(stones: list[int], blinks: int) -> int:
    """Sum the stone counts after blinking `blinks` times.

    Args:
        stones: List of initial stone values.
        blinks: Number of blinks to simulate.

    Returns:
        Total number of stones after the given number of blinks.
    """
    return sum(count_stones(value, blinks) for value in stones)


def solve_part_one(stones: list[int]) -> int:
    """Count stones after 25 blinks.

    Args:
        stones: Initial stone values parsed from input.

    Returns:
        Number of stones present after blinking 25 times.
    """
    return total_after(stones, 25)


def solve_part_two(stones: list[int]) -> int:
    """Count stones after 75 blinks.

    Args:
        stones: Initial stone values parsed from input.

    Returns:
        Number of stones present after blinking 75 times.
    """
    return total_after(stones, 75)


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_input(text)

    def part1(self, data: list[int]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[int]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=11, title="Plutonian Pebbles")
