"""2017 Day 17: Spinlock."""

from src.solution import Solution


class Puzzle(Solution[int]):
    def parse(self, text: str) -> int:
        try:
            steps = int(text.strip())
        except ValueError as error:
            raise ValueError("expected a nonnegative step count") from error
        if steps < 0:
            raise ValueError("expected a nonnegative step count")
        return steps

    def part1(self, data: int) -> int:
        buffer = [0]
        position = 0
        for value in range(1, 2018):
            position = (position + data) % len(buffer) + 1
            buffer.insert(position, value)
        return buffer[(position + 1) % len(buffer)]

    def after_zero(self, data: int, insertions: int) -> int:
        """Find the value after zero without storing the full spinlock buffer."""
        # Zero stays at index zero: only an insertion at index one changes its
        # successor, while the current index still evolves modulo buffer length.
        position = result = 0
        for value in range(1, insertions + 1):
            position = (position + data) % value + 1
            if position == 1:
                result = value
        return result

    def part2(self, data: int) -> int:
        return self.after_zero(data, 50000000)


solution = Puzzle(year=2017, day=17, title="Spinlock")
