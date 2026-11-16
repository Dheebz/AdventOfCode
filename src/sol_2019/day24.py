"""2019 Day 24: Planet of Discord."""

from src.solution import Solution

type Coordinate = tuple[int, int]
type Recursive = tuple[int, int, int]


class Puzzle(Solution[set[Coordinate]]):
    def parse(self, text: str) -> set[Coordinate]:
        lines = text.splitlines()
        if len(lines) != 5 or any(
            len(line) != 5 or set(line) - {".", "#"} for line in lines
        ):
            raise ValueError("expected a 5 by 5 bug grid")
        return {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        }

    def part1(self, data: set[Coordinate]) -> int:
        bugs = data.copy()
        seen = set()
        while True:
            rating = sum(1 << (5 * y + x) for x, y in bugs)
            if rating in seen:
                return rating
            seen.add(rating)
            next_bugs = set()
            for y in range(5):
                for x in range(5):
                    adjacent = sum(
                        (nx, ny) in bugs
                        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
                    )
                    if adjacent == 1 or (adjacent == 2 and (x, y) not in bugs):
                        next_bugs.add((x, y))
            bugs = next_bugs

    def recursive_neighbors(self, level: int, x: int, y: int) -> set[Recursive]:
        """Map each adjacent cell across the outer and inner recursive grids."""
        result = set()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            # The center opens onto an entire edge of the inner level; crossing
            # an outside edge leads to one cell adjacent to the outer center.
            if (nx, ny) == (2, 2):
                if dx == 1:
                    result.update((level + 1, 0, i) for i in range(5))
                elif dx == -1:
                    result.update((level + 1, 4, i) for i in range(5))
                elif dy == 1:
                    result.update((level + 1, i, 0) for i in range(5))
                else:
                    result.update((level + 1, i, 4) for i in range(5))
            elif nx < 0:
                result.add((level - 1, 1, 2))
            elif nx > 4:
                result.add((level - 1, 3, 2))
            elif ny < 0:
                result.add((level - 1, 2, 1))
            elif ny > 4:
                result.add((level - 1, 2, 3))
            else:
                result.add((level, nx, ny))
        return result

    def recursive(self, data: set[Coordinate], minutes: int) -> int:
        bugs = {(0, x, y) for x, y in data if (x, y) != (2, 2)}
        for _ in range(minutes):
            candidates = bugs | {
                neighbor
                for level, x, y in bugs
                for neighbor in self.recursive_neighbors(level, x, y)
            }
            next_bugs = set()
            for position in candidates:
                count = len(self.recursive_neighbors(*position) & bugs)
                if count == 1 or (count == 2 and position not in bugs):
                    next_bugs.add(position)
            bugs = next_bugs
        return len(bugs)

    def part2(self, data: set[Coordinate]) -> int:
        return self.recursive(data, 200)


solution = Puzzle(year=2019, day=24, title="Planet of Discord")
