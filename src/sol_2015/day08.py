"""2015 Day 8: Matchsticks."""

import ast

from src.solution import Solution

type Data = list[str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        for number, line in enumerate(lines, 1):
            try:
                value = ast.literal_eval(line)
            except (ValueError, SyntaxError) as error:
                raise ValueError(f"line {number}: invalid string literal") from error
            if (
                not isinstance(value, str)
                or not line.startswith('"')
                or not line.endswith('"')
            ):
                raise ValueError(f"line {number}: expected a quoted string")
        return lines

    def part1(self, data: Data) -> int:
        return sum(len(line) - len(ast.literal_eval(line)) for line in data)

    def part2(self, data: Data) -> int:
        return sum(2 + line.count('"') + line.count("\\") for line in data)


solution = Puzzle(year=2015, day=8, title="Matchsticks")
