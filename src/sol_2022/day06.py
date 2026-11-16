"""Tuning Trouble -- Advent of Code 2022 Day 6."""

from __future__ import annotations

from src.solution import Solution


def first_unique_window(stream: str, size: int) -> int:
    """Position after first window of given size with all unique chars."""
    for idx in range(size, len(stream) + 1):
        window = stream[idx - size : idx]
        if len(set(window)) == size:
            return idx
    return -1


type Data = str


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> str:
        """Return the datastream buffer."""
        return text.strip()

    def part1(self, stream: str) -> int:
        """Start-of-packet marker."""
        return first_unique_window(stream, 4)

    def part2(self, stream: str) -> int:
        """Start-of-message marker."""
        return first_unique_window(stream, 14)


solution = Puzzle(year=2022, day=6, title="Tuning Trouble")
