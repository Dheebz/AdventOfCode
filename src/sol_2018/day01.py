"""2018 Day 1: Chronal Calibration."""

from itertools import cycle

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            changes = [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected one integer change per line") from error
        if not changes:
            raise ValueError("expected at least one change")
        return changes

    def part1(self, data: list[int]) -> int:
        return sum(data)

    def part2(self, data: list[int]) -> int:
        """Find the first repeated frequency, assuming one is eventually reached."""
        frequency = 0
        seen = {0}
        for change in cycle(data):
            frequency += change
            if frequency in seen:
                return frequency
            seen.add(frequency)
        raise AssertionError("unreachable")


solution = Puzzle(year=2018, day=1, title="Chronal Calibration")
