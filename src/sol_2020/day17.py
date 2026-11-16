"""2020 Day 17: Conway Cubes."""

from collections import Counter
from itertools import product

from src.solution import Solution

type Data = set[tuple[int, int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0]) or set(line) - {".", "#"} for line in lines
            )
        ):
            raise ValueError("expected a rectangular cube slice")
        return {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        }

    def simulate(self, data: Data, dimensions: int, cycles: int = 6) -> int:
        """Evolve the input plane in the requested number of dimensions."""
        active = {(*position, *((0,) * (dimensions - 2))) for position in data}
        offsets = [
            offset for offset in product((-1, 0, 1), repeat=dimensions) if any(offset)
        ]
        for _ in range(cycles):
            neighbors = Counter(
                tuple(a + b for a, b in zip(position, offset, strict=True))
                for position in active
                for offset in offsets
            )
            # A zero-neighbor active cube cannot survive, so the sparse count
            # contains every candidate that could be active next cycle.
            active = {
                position
                for position, count in neighbors.items()
                if count == 3 or (count == 2 and position in active)
            }
        return len(active)

    def part1(self, data: Data) -> int:
        return self.simulate(data, 3)

    def part2(self, data: Data) -> int:
        return self.simulate(data, 4)


solution = Puzzle(year=2020, day=17, title="Conway Cubes")
