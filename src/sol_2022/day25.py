"""Full of Hot Air -- Advent of Code 2022 Day 25."""

from __future__ import annotations

from src.solution import Solution

VALUES = {"2": 2, "1": 1, "0": 0, "-": -1, "=": -2}
DIGITS = {v: k for k, v in VALUES.items()}


def snafu_to_int(s: str) -> int:
    """Convert SNAFU to integer."""
    value = 0
    for ch in s:
        value = value * 5 + VALUES[ch]
    return value


def int_to_snafu(value: int) -> str:
    """Convert integer to SNAFU representation."""
    digits = []
    while value:
        value, rem = divmod(value, 5)
        if rem > 2:
            rem -= 5
            value += 1
        digits.append(DIGITS[rem])
    return "".join(reversed(digits or ["0"]))


type Data = list[str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[str]:
        """Return list of SNAFU numbers."""
        return [line.strip() for line in text.strip().splitlines() if line.strip()]

    def part1(self, numbers: list[str]) -> str:
        """Sum numbers and return in SNAFU form."""
        total = sum(snafu_to_int(n) for n in numbers)
        return int_to_snafu(total)

    def part2(self, data: Data) -> None:
        return None


solution = Puzzle(year=2022, day=25, title="Full of Hot Air")
