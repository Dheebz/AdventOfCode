"""2017 Day 1: Inverse Captcha."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        digits = text.strip()
        if not digits or not digits.isascii() or not digits.isdecimal():
            raise ValueError("expected a nonempty sequence of digits")
        return digits

    def total(self, data: str, offset: int) -> int:
        return sum(
            int(digit)
            for index, digit in enumerate(data)
            if digit == data[(index + offset) % len(data)]
        )

    def part1(self, data: str) -> int:
        return self.total(data, 1)

    def part2(self, data: str) -> int:
        if len(data) % 2:
            raise ValueError("halfway comparison requires an even number of digits")
        return self.total(data, len(data) // 2)


solution = Puzzle(year=2017, day=1, title="Inverse Captcha")
