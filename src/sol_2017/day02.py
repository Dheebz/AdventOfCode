"""2017 Day 2: Corruption Checksum."""

from itertools import combinations

from src.solution import Solution

type Data = list[list[int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        rows = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                row = list(map(int, line.split()))
                if not row or any(value <= 0 for value in row):
                    raise ValueError
            except ValueError as error:
                raise ValueError(
                    f"line {number}: expected positive integers"
                ) from error
            rows.append(row)
        return rows

    def part1(self, data: Data) -> int:
        return sum(max(row) - min(row) for row in data)

    def part2(self, data: Data) -> int:
        total = 0
        for row in data:
            quotients = [
                max(a, b) // min(a, b)
                for a, b in combinations(row, 2)
                if max(a, b) % min(a, b) == 0
            ]
            if len(quotients) != 1:
                raise ValueError("each row must contain exactly one divisible pair")
            total += quotients[0]
        return total


solution = Puzzle(year=2017, day=2, title="Corruption Checksum")
