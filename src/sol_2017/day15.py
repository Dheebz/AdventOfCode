"""2017 Day 15: Dueling Generators."""

import re

from src.solution import Solution


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        lines = text.splitlines()
        if len(lines) != 2:
            raise ValueError("expected two generator seeds")
        matches = [
            re.fullmatch(r"Generator ([AB]) starts with (\d+)", line) for line in lines
        ]
        if not all(matches) or [match[1] for match in matches if match] != ["A", "B"]:
            raise ValueError("expected generator A followed by B")
        values = [int(match[2]) for match in matches if match]
        if any(not 0 < value < 2147483647 for value in values):
            raise ValueError("seed outside generator range")
        return values[0], values[1]

    def judge(self, data: tuple[int, int], pairs: int, *, picky: bool) -> int:
        a, b = data
        matches = 0
        for _ in range(pairs):
            a = a * 16807 % 2147483647
            b = b * 48271 % 2147483647
            if picky:
                while a % 4:
                    a = a * 16807 % 2147483647
                while b % 8:
                    b = b * 48271 % 2147483647
            matches += (a & 65535) == (b & 65535)
        return matches

    def part1(self, data: tuple[int, int]) -> int:
        return self.judge(data, 40000000, picky=False)

    def part2(self, data: tuple[int, int]) -> int:
        return self.judge(data, 5000000, picky=True)


solution = Puzzle(year=2017, day=15, title="Dueling Generators")
