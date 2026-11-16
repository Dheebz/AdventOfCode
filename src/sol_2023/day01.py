"""2023 Day 1: Trebuchet?!."""

from __future__ import annotations

from collections.abc import Iterable

from src.solution import Solution

WORDS = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
}


def parse_input(raw: str) -> list[str]:
    """Return list of calibration lines."""
    return [line for line in raw.strip().splitlines() if line]


def calibration_value(line: str, allow_words: bool) -> int:
    """Extract first and last digit (optionally spelled) from a line."""
    digits: list[int] = []
    # Advance one character at a time so overlapping words, such as
    # "twone", contribute both digits.
    for i, ch in enumerate(line):
        if ch.isdigit():
            digits.append(int(ch))
        elif allow_words:
            for word, value in WORDS.items():
                if line.startswith(word, i):
                    digits.append(value)
                    break
    return digits[0] * 10 + digits[-1]


def solve_part_one(lines: Iterable[str]) -> int:
    """Sum calibration values using only numeric digits."""
    return sum(calibration_value(line, allow_words=False) for line in lines)


def solve_part_two(lines: Iterable[str]) -> int:
    """Sum calibration values allowing spelled-out digits."""
    return sum(calibration_value(line, allow_words=True) for line in lines)


type Data = list[str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=1, title="Trebuchet?!")
