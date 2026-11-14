"""2016 Day 19: An Elephant Named Joseph."""

from src.solution import Solution


class Puzzle(Solution[int]):
    def parse(self, text: str) -> int:
        try:
            elves = int(text.strip())
        except ValueError as error:
            raise ValueError("expected a positive elf count") from error
        if elves < 1:
            raise ValueError("expected a positive elf count")
        return elves

    def part1(self, data: int) -> int:
        # The standard Josephus recurrence reduces n to its largest power of 2.
        power = 1 << (data.bit_length() - 1)
        return 2 * (data - power) + 1

    def part2(self, data: int) -> int:
        # Opposite-elimination winners follow intervals bounded by powers of 3.
        power = 1
        while power * 3 <= data:
            power *= 3
        if data == power:
            return data
        return data - power + max(0, data - 2 * power)


solution = Puzzle(year=2016, day=19, title="An Elephant Named Joseph")
