"""2025 Day 5: Cafeteria."""

from bisect import bisect_right

from src.solution import Solution

type Range = tuple[int, int]
type Data = tuple[list[Range], list[int]]


class Puzzle(Solution[Data]):
    """Compare ingredient IDs with inclusive freshness ranges."""

    def parse(self, text: str) -> Data:
        """Read freshness ranges and the available ingredient IDs."""
        try:
            first, second = text.strip().split("\n\n")
            ranges = []
            for line in first.splitlines():
                a, b = map(int, line.split("-"))
                if not 0 <= a <= b:
                    raise ValueError
                ranges.append((a, b))
            numbers = [int(line) for line in second.splitlines()]
            if not ranges or any(number < 0 for number in numbers):
                raise ValueError
            return ranges, numbers
        except ValueError as error:
            raise ValueError("expected fresh ID ranges and available IDs") from error

    def merge(self, ranges: list[Range]) -> list[Range]:
        """Coalesce inclusive overlapping or adjacent ID ranges in order."""
        merged: list[Range] = []
        for start, end in sorted(ranges):
            if merged and start <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
            else:
                merged.append((start, end))
        return merged

    def part1(self, data: Data) -> int:
        """Count available IDs contained in at least one freshness range."""
        merged = self.merge(data[0])
        starts = [start for start, _ in merged]
        return sum(
            (index := bisect_right(starts, value) - 1) >= 0
            and value <= merged[index][1]
            for value in data[1]
        )

    def part2(self, data: Data) -> int:
        """Count distinct fresh IDs across all inclusive ranges."""
        return sum(end - start + 1 for start, end in self.merge(data[0]))


solution = Puzzle(year=2025, day=5, title="Cafeteria")
