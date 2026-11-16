"""2025 Day 9: Movie Theater."""

from itertools import combinations

from src.solution import Solution

type Point = tuple[int, int]


class Puzzle(Solution[list[Point]]):
    """Find large rectangles between red tiles on an orthogonal polygon."""

    def parse(self, text: str) -> list[Point]:
        """Read distinct vertices forming an axis-aligned closed boundary."""
        points = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                x, y = map(int, line.split(","))
            except ValueError as error:
                raise ValueError(f"line {number}: expected x,y coordinate") from error
            if (x, y) in points:
                raise ValueError(f"line {number}: duplicate point")
            points.append((x, y))
        if len(points) < 4 or any(
            a[0] != b[0] and a[1] != b[1]
            for a, b in zip(points, points[1:] + points[:1], strict=True)
        ):
            raise ValueError("expected an axis-aligned closed polygon")
        return points

    def area(self, a: Point, b: Point) -> int:
        """Count tiles in the inclusive rectangle with opposite corners a and b."""
        return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)

    def part1(self, data: list[Point]) -> int:
        """Find the largest inclusive rectangle between any two red tiles."""
        return max(self.area(a, b) for a, b in combinations(data, 2))

    def inside(self, data: list[Point], x2: int, y2: int) -> bool:
        """Test doubled coordinates against the polygon, including its boundary.

        Doubling permits half-integer rectangle centers without floating point.
        Half-open edge intervals avoid counting a polygon vertex twice.
        """
        crossings = 0
        for (x1, y1), (x, y) in zip(data, data[1:] + data[:1], strict=True):
            if x1 == x:
                if x2 == 2 * x and 2 * min(y1, y) <= y2 <= 2 * max(y1, y):
                    return True
                if 2 * min(y1, y) <= y2 < 2 * max(y1, y) and 2 * x > x2:
                    crossings += 1
            elif y2 == 2 * y and 2 * min(x1, x) <= x2 <= 2 * max(x1, x):
                return True
        return bool(crossings % 2)

    def part2(self, data: list[Point]) -> int:
        """Find the largest such rectangle contained in the polygon."""
        edges = list(zip(data, data[1:] + data[:1], strict=True))
        candidates = sorted(
            ((self.area(a, b), a, b) for a, b in combinations(data, 2)), reverse=True
        )
        for area, a, b in candidates:
            left, right = sorted((a[0], b[0]))
            top, bottom = sorted((a[1], b[1]))
            if any(
                (
                    x1 == x2
                    and left < x1 < right
                    and max(min(y1, y2), top) < min(max(y1, y2), bottom)
                )
                or (
                    y1 == y2
                    and top < y1 < bottom
                    and max(min(x1, x2), left) < min(max(x1, x2), right)
                )
                for (x1, y1), (x2, y2) in edges
            ):
                continue
            # If no edge crosses the rectangle interior, its center decides
            # whether the entire interior lies inside the polygon.
            if self.inside(data, left + right, top + bottom):
                return area
        raise ValueError("no rectangle inside polygon")


solution = Puzzle(year=2025, day=9, title="Movie Theater")
