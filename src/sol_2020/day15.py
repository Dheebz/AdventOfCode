"""2020 Day 15: Rambunctious Recitation."""

from array import array

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            numbers = [int(value) for value in text.strip().split(",")]
        except ValueError as error:
            raise ValueError("expected comma-separated starting numbers") from error
        if not numbers or any(value < 0 for value in numbers):
            raise ValueError("expected nonnegative starting numbers")
        return numbers

    def spoken(self, data: list[int], turn: int) -> int:
        """Return the number at the one-based turn of the memory game."""
        if turn < 1:
            raise ValueError("turn must be positive")
        if turn <= len(data):
            return data[turn - 1]
        # Store one-based last-seen turns in a compact array; zero means unseen.
        # Starting values outside the array are rare and tracked separately.
        seen = array("I", [0]) * turn
        large = {}
        for index, number in enumerate(data[:-1], 1):
            if number < turn:
                seen[number] = index
            else:
                large[number] = index
        current = data[-1]
        for index in range(len(data), turn):
            if current < turn:
                previous = seen[current]
                seen[current] = index
            else:
                previous = large.get(current, 0)
                large[current] = index
            current = index - previous if previous else 0
        return current

    def part1(self, data: list[int]) -> int:
        return self.spoken(data, 2020)

    def part2(self, data: list[int]) -> int:
        return self.spoken(data, 30000000)


solution = Puzzle(year=2020, day=15, title="Rambunctious Recitation")
