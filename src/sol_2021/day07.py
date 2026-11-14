"""The Treachery of Whales -- Advent of Code 2021 Day 7."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[int]:
    """Parse crab positions from the input.

    Args:
        raw: Comma-separated starting positions.

    Returns:
        List of crab starting positions.
    """
    return [int(value) for value in raw.strip().split(",") if value]


def solve_part_one(positions: list[int]) -> int:
    """Compute the minimum fuel for linear movement costs.

    Args:
        positions: Starting horizontal positions for each crab.

    Returns:
        Minimum fuel required when moving to the optimal position.
    """
    sorted_positions = sorted(positions)
    median = sorted_positions[len(sorted_positions) // 2]
    return sum(abs(p - median) for p in positions)


def triangular(n: int) -> int:
    """Compute the triangular number for the given distance.

    Args:
        n: Distance to convert into triangular cost.

    Returns:
        Triangular cost for moving `n` steps.
    """
    return n * (n + 1) // 2


def solve_part_two(positions: list[int]) -> int:
    """Compute the minimum fuel when costs grow triangularly.

    Args:
        positions: Starting positions of each crab.

    Returns:
        Minimum fuel required using triangular costs.
    """
    avg = sum(positions) / len(positions)
    candidates = [int(avg), int(avg) + 1]
    return min(
        sum(triangular(abs(p - target)) for p in positions) for target in candidates
    )


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        """Parse crab positions from the input."""
        return parse_input(text)

    def part1(self, data: list[int]) -> int:
        """Compute the minimum fuel for linear movement costs."""
        return solve_part_one(data)

    def part2(self, data: list[int]) -> int:
        """Compute the minimum fuel when costs grow triangularly."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=7, title="The Treachery of Whales")
