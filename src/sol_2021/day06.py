"""Lanternfish -- Advent of Code 2021 Day 6."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[int]:
    """Parse the initial lanternfish timers from the input.

    Args:
        raw: Comma-separated timer values.

    Returns:
        List of initial timer values.
    """
    return [int(value) for value in raw.strip().split(",") if value]


def simulate(fish: list[int], days: int) -> int:
    """Simulate lanternfish reproduction for the given number of days.

    Args:
        fish: Initial timer counts.
        days: Number of days to simulate.

    Returns:
        Total number of fish after the simulation.
    """
    counts = [0] * 9
    for timer in fish:
        counts[timer] += 1
    for _ in range(days):
        born = counts[0]
        counts = counts[1:] + [born]
        counts[6] += born
    return sum(counts)


def solve_part_one(fish: list[int]) -> int:
    """Compute the total population after 80 days.

    Args:
        fish: Initial lanternfish timers.

    Returns:
        Total fish count after 80 days.
    """
    return simulate(fish, 80)


def solve_part_two(fish: list[int]) -> int:
    """Compute the total population after 256 days.

    Args:
        fish: Initial lanternfish timers.

    Returns:
        Total fish count after 256 days.
    """
    return simulate(fish, 256)


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        """Parse the initial lanternfish timers from the input."""
        return parse_input(text)

    def part1(self, data: list[int]) -> int:
        """Compute the total population after 80 days."""
        return solve_part_one(data)

    def part2(self, data: list[int]) -> int:
        """Compute the total population after 256 days."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=6, title="Lanternfish")
