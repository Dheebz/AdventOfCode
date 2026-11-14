"""Advent of Code 2024 Day 03: Mull It Over."""

from __future__ import annotations

import re
from collections.abc import Iterable

from src.solution import Solution

MUL_RE = re.compile(r"mul\((\d{1,3}),(\d{1,3})\)")

TOKEN_RE = re.compile(r"mul\(\d{1,3},\d{1,3}\)|do\(\)|don't\(\)")

Data = str


def scan_muls(text: str) -> Iterable[tuple[int, int]]:
    """Yield each multiplication pair found in the script.

    Args:
        text: Script contents to scan.

    Yields:
        Tuples of (multiplicand, multiplier) parsed from `mul(...)` tokens.
    """
    for a, b in MUL_RE.findall(text):
        yield int(a), int(b)


def parse_input(raw: str) -> Data:
    """Return the script text for token scanning.

    Args:
        raw: Raw puzzle input containing the script.

    Returns:
        Stripped script text.
    """
    return raw.strip()


def solve_part_one(text: Data) -> int:
    """Sum every multiplication instruction in the script.

    Args:
        text: Script produced by `parse_input`.

    Returns:
        Sum of all multiplicative operations in the script.
    """
    return sum(a * b for a, b in scan_muls(text))


def solve_part_two(text: Data) -> int:
    """Sum the multiplication instructions that run while enabled.

    Args:
        text: Script produced by `parse_input`.

    Returns:
        Sum of `mul(...)` operations executed between `do()`/`don't()` tokens.
    """
    enabled = True
    total = 0
    for token in TOKEN_RE.finditer(text):
        value = token.group()
        if value == "do()":
            enabled = True
        elif value == "don't()":
            enabled = False
        elif enabled:
            match = MUL_RE.fullmatch(value)
            if match is None:
                raise ValueError("invalid multiplication token")
            a, b = map(int, match.groups())
            total += a * b
    return total


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=3, title="Mull It Over")
