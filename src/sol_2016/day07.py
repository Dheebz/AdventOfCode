"""2016 Day 7: Internet Protocol Version 7."""

import re

from src.solution import Solution

type Address = tuple[list[str], list[str]]


class Puzzle(Solution[list[Address]]):
    def parse(self, text: str) -> list[Address]:
        addresses = []
        for number, line in enumerate(text.splitlines(), 1):
            if not re.fullmatch(r"[a-z]+(?:\[[a-z]+\][a-z]+)*", line):
                raise ValueError(f"line {number}: invalid address")
            parts = re.split(r"[\[\]]", line)
            addresses.append((parts[::2], parts[1::2]))
        return addresses

    def abba(self, text: str) -> bool:
        return any(
            a == d and b == c and a != b
            for a, b, c, d in zip(text, text[1:], text[2:], text[3:], strict=False)
        )

    def part1(self, data: list[Address]) -> int:
        return sum(
            any(map(self.abba, outside)) and not any(map(self.abba, inside))
            for outside, inside in data
        )

    def part2(self, data: list[Address]) -> int:
        count = 0
        for outside, inside in data:
            abas = {
                (a, b)
                for text in outside
                for a, b, c in zip(text, text[1:], text[2:], strict=False)
                if a == c and a != b
            }
            if any(
                (b, a) in abas
                for text in inside
                for a, b, c in zip(text, text[1:], text[2:], strict=False)
                if a == c and a != b
            ):
                count += 1
        return count


solution = Puzzle(year=2016, day=7, title="Internet Protocol Version 7")
