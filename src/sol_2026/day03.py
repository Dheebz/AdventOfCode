"""2026 Day 3: Foggy Forest."""

from itertools import combinations

from src.solution import Solution

type Point = tuple[int, int]
type Data = set[Point]


class Puzzle(Solution[Data]):
    """Count squares whose four corners are trees."""

    def parse(self, text: str) -> Data:
        """Parse a rectangular map into the coordinates of its trees."""
        rows = text.splitlines()
        if (
            not rows
            or not rows[0]
            or any(len(row) != len(rows[0]) or set(row) - {".", "#"} for row in rows)
        ):
            raise ValueError("expected a rectangular map of trees and open ground")
        return {
            (x, y)
            for y, row in enumerate(rows)
            for x, cell in enumerate(row)
            if cell == "#"
        }

    def count_squares(self, trees: Data, *, aligned: bool) -> int:
        """Count squares using each square's uniquely oriented upper edge.

        Choose an edge pointing right and not upwards, then rotate its vector
        clockwise to find the other corners. Every square has exactly one edge
        in that direction; an aligned square's edge is horizontal.
        """
        total = 0
        for (x1, y1), (x2, y2) in combinations(
            sorted(trees, key=lambda p: (p[1], p[0])), 2
        ):
            dx, dy = x2 - x1, y2 - y1
            if dx > 0 and (not aligned or dy == 0):
                if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
                    total += 1
        return total

    def part1(self, data: Data) -> int:
        """Count squares aligned with the map's rows and columns."""
        return self.count_squares(data, aligned=True)

    def part2(self, data: Data) -> int:
        """Count squares at any angle, including aligned squares."""
        return self.count_squares(data, aligned=False)


solution = Puzzle(year=2026, day=3, title="Foggy Forest")
