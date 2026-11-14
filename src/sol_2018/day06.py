"""2018 Day 6: Chronal Coordinates."""

from collections import Counter

from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[list[Coordinate]]):
    def parse(self, text: str) -> list[Coordinate]:
        points = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                x, y = map(int, line.split(", "))
            except ValueError as error:
                raise ValueError(f"line {number}: expected x, y") from error
            if (x, y) in points:
                raise ValueError(f"line {number}: duplicate coordinate")
            points.append((x, y))
        if not points:
            raise ValueError("no coordinates")
        return points

    def part1(self, data: list[Coordinate]) -> int:
        min_x, max_x = min(x for x, _ in data), max(x for x, _ in data)
        min_y, max_y = min(y for _, y in data), max(y for _, y in data)
        areas: Counter[int] = Counter()
        infinite = set()
        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                distances = [abs(x - px) + abs(y - py) for px, py in data]
                closest = min(distances)
                if distances.count(closest) == 1:
                    index = distances.index(closest)
                    areas[index] += 1
                    if x in (min_x, max_x) or y in (min_y, max_y):
                        infinite.add(index)
        return max(
            (area for index, area in areas.items() if index not in infinite), default=0
        )

    def safe_region(self, data: list[Coordinate], threshold: int) -> int:
        """Count points whose total distance is strictly below the threshold."""
        # Beyond this margin on either axis, that axis alone contributes at
        # least threshold across all points, so the safe region cannot extend farther.
        margin = threshold // len(data) + 1
        min_x, max_x = (
            min(x for x, _ in data) - margin,
            max(x for x, _ in data) + margin,
        )
        min_y, max_y = (
            min(y for _, y in data) - margin,
            max(y for _, y in data) + margin,
        )
        return sum(
            sum(abs(x - px) + abs(y - py) for px, py in data) < threshold
            for x in range(min_x, max_x + 1)
            for y in range(min_y, max_y + 1)
        )

    def part2(self, data: list[Coordinate]) -> int:
        return self.safe_region(data, 10000)


solution = Puzzle(year=2018, day=6, title="Chronal Coordinates")
