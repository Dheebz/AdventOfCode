"""2020 Day 2: Password Philosophy."""

import re

from src.solution import Solution

type Entry = tuple[int, int, str, str]
LINE = re.compile(r"(\d+)-(\d+) ([a-z]): ([a-z]+)")


class Puzzle(Solution[list[Entry]]):
    def parse(self, text: str) -> list[Entry]:
        entries = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid password policy")
            low, high, letter, password = match.groups()
            if not 1 <= int(low) <= int(high):
                raise ValueError(f"line {number}: invalid bounds")
            entries.append((int(low), int(high), letter, password))
        return entries

    def part1(self, data: list[Entry]) -> int:
        return sum(
            low <= password.count(letter) <= high
            for low, high, letter, password in data
        )

    def part2(self, data: list[Entry]) -> int:
        return sum(
            (
                (low <= len(password) and password[low - 1] == letter)
                != (high <= len(password) and password[high - 1] == letter)
            )
            for low, high, letter, password in data
        )


solution = Puzzle(year=2020, day=2, title="Password Philosophy")
