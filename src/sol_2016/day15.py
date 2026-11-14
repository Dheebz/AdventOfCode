"""2016 Day 15: Timing is Everything."""

import re
from math import gcd, lcm

from src.solution import Solution

type Data = list[tuple[int, int, int]]
PATTERN = re.compile(
    r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)\."
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        discs = []
        for number, line in enumerate(text.splitlines(), 1):
            match = PATTERN.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid disc")
            disc, positions, initial = map(int, match.groups())
            if (
                disc < 1
                or positions < 1
                or initial >= positions
                or any(d == disc for d, _, _ in discs)
            ):
                raise ValueError(f"line {number}: invalid disc values")
            discs.append((disc, positions, initial))
        if not discs:
            raise ValueError("no discs")
        return discs

    def earliest(self, data: Data) -> int:
        """Find the earliest drop time satisfying every disc's congruence."""
        time, step = 0, 1
        for number, positions, initial in data:
            # Existing solutions differ by `step`. The gcd check detects
            # incompatible congruences before searching; the lcm preserves them.
            if (time + number + initial) % gcd(step, positions):
                raise ValueError("disc timings have no solution")
            while (time + number + initial) % positions:
                time += step
            step = lcm(step, positions)
        return time

    def part1(self, data: Data) -> int:
        return self.earliest(data)

    def part2(self, data: Data) -> int:
        return self.earliest([*data, (max(d for d, _, _ in data) + 1, 11, 0)])


solution = Puzzle(year=2016, day=15, title="Timing is Everything")
