"""2017 Day 11: Hex Ed."""

from src.solution import Solution

DIRECTIONS = {
    "n": (0, 1),
    "ne": (1, 0),
    "se": (1, -1),
    "s": (0, -1),
    "sw": (-1, 0),
    "nw": (-1, 1),
}


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        data = text.strip().split(",")
        if any(direction not in DIRECTIONS for direction in data):
            raise ValueError("expected comma-separated hex directions")
        return data

    def distances(self, data: list[str]) -> tuple[int, int]:
        """Return final and greatest distances using axial hex coordinates."""
        x = y = maximum = 0
        for direction in data:
            dx, dy = DIRECTIONS[direction]
            x += dx
            y += dy
            # The implicit third cube coordinate is -x-y.
            maximum = max(maximum, (abs(x) + abs(y) + abs(x + y)) // 2)
        return (abs(x) + abs(y) + abs(x + y)) // 2, maximum

    def part1(self, data: list[str]) -> int:
        return self.distances(data)[0]

    def part2(self, data: list[str]) -> int:
        return self.distances(data)[1]


solution = Puzzle(year=2017, day=11, title="Hex Ed")
