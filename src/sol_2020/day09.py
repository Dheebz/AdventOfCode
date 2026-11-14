"""2020 Day 9: Encoding Error."""

from collections import Counter

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            numbers = [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected integer values") from error
        if any(number < 0 for number in numbers):
            raise ValueError("expected nonnegative values")
        return numbers

    def invalid(self, data: list[int], preamble: int) -> int:
        if preamble < 2 or len(data) <= preamble:
            raise ValueError("invalid preamble length")
        window = Counter(data[:preamble])
        for index in range(preamble, len(data)):
            value = data[index]
            if not any(
                value - a in window and (value - a != a or count > 1)
                for a, count in window.items()
            ):
                return value
            outgoing = data[index - preamble]
            window[outgoing] -= 1
            if not window[outgoing]:
                del window[outgoing]
            window[value] += 1
        raise ValueError("all values are valid")

    def weakness(self, data: list[int], target: int) -> int:
        """Find a contiguous range of at least two values summing to target."""
        # Parsing requires nonnegative values, so dropping the left edge can
        # only reduce the sum and the sliding window cannot skip a solution.
        start = total = 0
        for end, value in enumerate(data):
            total += value
            while total > target and start < end:
                total -= data[start]
                start += 1
            if total == target and end - start >= 1:
                block = data[start : end + 1]
                return min(block) + max(block)
        raise ValueError("no contiguous range sums to target")

    def part1(self, data: list[int]) -> int:
        return self.invalid(data, 25)

    def part2(self, data: list[int]) -> int:
        return self.weakness(data, self.part1(data))


solution = Puzzle(year=2020, day=9, title="Encoding Error")
