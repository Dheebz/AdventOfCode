"""Beacon Exclusion Zone -- Advent of Code 2022 Day 15."""

from __future__ import annotations

from src.solution import Solution

Sensor = tuple[int, int, int]  # x, y, distance to beacon


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge overlapping intervals."""
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end + 1:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def covered_on_row(sensors: list[Sensor], row: int) -> list[tuple[int, int]]:
    """Intervals of x covered on given row."""
    intervals: list[tuple[int, int]] = []
    for sx, sy, dist in sensors:
        remaining = dist - abs(sy - row)
        if remaining < 0:
            continue
        intervals.append((sx - remaining, sx + remaining))
    return merge_intervals(intervals)


type Data = tuple[list[Sensor], set[tuple[int, int]]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> tuple[list[Sensor], set[tuple[int, int]]]:
        """Return sensors with their manhattan radius and set of beacon positions."""
        sensors: list[Sensor] = []
        beacons: set[tuple[int, int]] = set()
        for line in text.strip().splitlines():
            parts = line.replace(",", "").replace(":", "").split()
            sx = int(parts[2].split("=")[1])
            sy = int(parts[3].split("=")[1])
            bx = int(parts[8].split("=")[1])
            by = int(parts[9].split("=")[1])
            dist = abs(sx - bx) + abs(sy - by)
            sensors.append((sx, sy, dist))
            beacons.add((bx, by))
        return sensors, beacons

    def excluded(self, data: Data, row: int) -> int:
        """Count covered positions on a row, excluding known beacons."""
        sensors, beacons = data
        intervals = covered_on_row(sensors, row)
        blocked = sum(end - start + 1 for start, end in intervals)
        return blocked - sum(
            1
            for bx, by in beacons
            if by == row and any(start <= bx <= end for start, end in intervals)
        )

    def tuning_frequency(self, data: Data, limit: int) -> int:
        """Find the puzzle's uncovered position among boundary intersections.

        Candidate generation assumes the unique solution lies at an intersection
        of sensor perimeters or the search-square boundary. The uniqueness check
        applies to these candidates, not every coordinate in the search area.
        """
        sensors, _ = data
        # Manhattan-distance boundaries are diagonals x+y=c and x-y=c. A
        # single uncovered point must lie just outside the exclusion regions.
        ascending = set()
        descending = set()
        for x, y, radius in sensors:
            border = radius + 1
            ascending.update((x + y - border, x + y + border))
            descending.update((x - y - border, x - y + border))
        candidates = {(0, 0), (0, limit), (limit, 0), (limit, limit)}
        for value in ascending:
            candidates.update(
                ((0, value), (limit, value - limit), (value, 0), (value - limit, limit))
            )
        for value in descending:
            candidates.update(
                (
                    (0, -value),
                    (limit, limit - value),
                    (value, 0),
                    (value + limit, limit),
                )
            )
        for a in ascending:
            for b in descending:
                if (a + b) % 2 == 0:
                    candidates.add(((a + b) // 2, (a - b) // 2))
        uncovered = [
            (x, y)
            for x, y in candidates
            if 0 <= x <= limit
            and 0 <= y <= limit
            and all(abs(x - sx) + abs(y - sy) > radius for sx, sy, radius in sensors)
        ]
        if len(uncovered) != 1:
            raise ValueError("expected exactly one uncovered position")
        x, y = uncovered[0]
        return x * 4_000_000 + y

    def part1(self, data: Data) -> int:
        return self.excluded(data, 2_000_000)

    def part2(self, data: Data) -> int:
        return self.tuning_frequency(data, 4_000_000)


solution = Puzzle(year=2022, day=15, title="Beacon Exclusion Zone")
