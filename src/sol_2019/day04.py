"""2019 Day 4: Secure Container."""

from itertools import groupby

from src.solution import Solution


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        try:
            low, high = map(int, text.strip().split("-"))
            if not 100000 <= low <= high <= 999999:
                raise ValueError
        except ValueError as error:
            raise ValueError(
                "expected an ordered range of six-digit numbers"
            ) from error
        return low, high

    def valid(self, number: int, *, exact_pair: bool) -> bool:
        digits = str(number)
        if any(a > b for a, b in zip(digits, digits[1:], strict=False)):
            return False
        groups = [sum(1 for _ in group) for _, group in groupby(digits)]
        return 2 in groups if exact_pair else any(size >= 2 for size in groups)

    def part1(self, data: tuple[int, int]) -> int:
        return sum(
            self.valid(number, exact_pair=False)
            for number in range(data[0], data[1] + 1)
        )

    def part2(self, data: tuple[int, int]) -> int:
        return sum(
            self.valid(number, exact_pair=True)
            for number in range(data[0], data[1] + 1)
        )


solution = Puzzle(year=2019, day=4, title="Secure Container")
