"""2025 Day 4: Printing Department."""

from collections import deque

from src.solution import Solution

type Coordinate = tuple[int, int]
DELTAS = tuple((x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y)


class Puzzle(Solution[set[Coordinate]]):
    """Find accessible paper rolls as neighboring rolls are removed."""

    def parse(self, text: str) -> set[Coordinate]:
        """Read roll coordinates from a rectangular diagram."""
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0]) or set(line) - {".", "@"} for line in lines
            )
        ):
            raise ValueError("expected a rectangular grid of paper rolls")
        return {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "@"
        }

    def adjacent(self, data: set[Coordinate], position: Coordinate) -> int:
        """Count occupied positions in the eight neighboring cells."""
        x, y = position
        return sum((x + dx, y + dy) in data for dx, dy in DELTAS)

    def part1(self, data: set[Coordinate]) -> int:
        """Count rolls initially surrounded by fewer than four rolls."""
        return sum(self.adjacent(data, position) < 4 for position in data)

    def part2(self, data: set[Coordinate]) -> int:
        """Count all rolls accessible after repeatedly removing accessible rolls."""
        remaining = data.copy()
        counts = {
            position: self.adjacent(remaining, position) for position in remaining
        }
        queue = deque(position for position, count in counts.items() if count < 4)
        # Only neighbors of a removed roll can become newly accessible.
        while queue:
            position = queue.popleft()
            if position not in remaining:
                continue
            remaining.remove(position)
            x, y = position
            for dx, dy in DELTAS:
                neighbor = (x + dx, y + dy)
                if neighbor in remaining:
                    counts[neighbor] -= 1
                    if counts[neighbor] < 4:
                        queue.append(neighbor)
        return len(data) - len(remaining)


solution = Puzzle(year=2025, day=4, title="Printing Department")
