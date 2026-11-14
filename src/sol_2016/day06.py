"""2016 Day 6: Signals and Noise."""

from collections import Counter

from src.solution import Solution


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0])
                or not line.isascii()
                or not line.islower()
                or not line.isalpha()
                for line in lines
            )
        ):
            raise ValueError("expected equal-length lowercase messages")
        return lines

    def decode(self, data: list[str], *, least: bool) -> str:
        result = []
        for column in zip(*data, strict=True):
            counts = Counter(column)
            result.append(
                min(
                    counts,
                    key=lambda char: (counts[char] if least else -counts[char], char),
                )
            )
        return "".join(result)

    def part1(self, data: list[str]) -> str:
        return self.decode(data, least=False)

    def part2(self, data: list[str]) -> str:
        return self.decode(data, least=True)


solution = Puzzle(year=2016, day=6, title="Signals and Noise")
