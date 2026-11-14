"""2015 Day 10: Elves Look, Elves Say."""

from itertools import groupby

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        sequence = text.strip()
        if not sequence or not sequence.isascii() or not sequence.isdecimal():
            raise ValueError("expected a nonempty sequence of digits")
        return sequence

    def length_after(self, data: str, rounds: int) -> int:
        for _ in range(rounds):
            data = "".join(
                f"{sum(1 for _ in group)}{digit}" for digit, group in groupby(data)
            )
        return len(data)

    def part1(self, data: str) -> int:
        return self.length_after(data, 40)

    def part2(self, data: str) -> int:
        return self.length_after(data, 50)


solution = Puzzle(year=2015, day=10, title="Elves Look, Elves Say")
