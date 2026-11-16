"""2017 Day 24: Electromagnetic Moat."""

from functools import cache

from src.solution import Solution

type Data = tuple[tuple[int, int], ...]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        components = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                a, b = map(int, line.split("/"))
                if a < 0 or b < 0:
                    raise ValueError
            except ValueError as error:
                raise ValueError(f"line {number}: invalid component") from error
            components.append((a, b))
        return tuple(components)

    def best(self, data: Data) -> tuple[int, tuple[int, int]]:
        """Find strongest and longest bridges, preserving duplicate components.

        The used-bit mask identifies components by index, not by port values;
        the longest result is ordered by length first and strength second.
        """

        @cache
        def visit(port: int, used: int) -> tuple[int, tuple[int, int]]:
            strongest = 0
            longest = (0, 0)
            for i, (a, b) in enumerate(data):
                if used & (1 << i) or (port != a and port != b):
                    continue
                next_port = b if port == a else a
                strength, (length, long_strength) = visit(next_port, used | (1 << i))
                strongest = max(strongest, a + b + strength)
                longest = max(longest, (length + 1, long_strength + a + b))
            return strongest, longest

        return visit(0, 0)

    def part1(self, data: Data) -> int:
        return self.best(data)[0]

    def part2(self, data: Data) -> int:
        return self.best(data)[1][1]


solution = Puzzle(year=2017, day=24, title="Electromagnetic Moat")
