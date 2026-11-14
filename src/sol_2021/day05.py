"""Hydrothermal Venture -- Advent of Code 2021 Day 5."""

from __future__ import annotations

from src.solution import Solution

Point = tuple[int, int]
Segment = tuple[Point, Point]


def parse_input(raw: str) -> list[Segment]:
    """Parse the hydrothermal vent descriptions into line segments.

    Args:
        raw: Input text with one segment per line in ``x1,y1 -> x2,y2`` format.

    Returns:
        List of segment endpoints.
    """
    segments = []
    for line in raw.strip().splitlines():
        if not line.strip():
            continue
        start_str, end_str = line.split(" -> ")
        x1, y1 = (int(x) for x in start_str.split(","))
        x2, y2 = (int(x) for x in end_str.split(","))
        segments.append(((x1, y1), (x2, y2)))
    return segments


def points_on_segment(segment: Segment, include_diagonal: bool) -> list[Point]:
    """List every grid point that lies on the specified segment.

    Args:
        segment: Pair of start/end coordinates.
        include_diagonal: Include diagonal segments when True.

    Returns:
        List of points traversed along the segment.
    """
    (x1, y1), (x2, y2) = segment
    dx = x2 - x1
    dy = y2 - y1
    if dx != 0:
        dx = dx // abs(dx)
    if dy != 0:
        dy = dy // abs(dy)
    if not include_diagonal and dx != 0 and dy != 0:
        return []

    points = []
    x, y = x1, y1
    points.append((x, y))
    while (x, y) != (x2, y2):
        x += dx
        y += dy
        points.append((x, y))
    return points


def count_overlaps(segments: list[Segment], include_diagonal: bool) -> int:
    """Count how many points are overlapped by at least two segments.

    Args:
        segments: Line segments to inspect.
        include_diagonal: Include diagonal lines when True.

    Returns:
        Number of points covered by two or more segments.
    """
    counts: dict[Point, int] = {}
    for segment in segments:
        for point in points_on_segment(segment, include_diagonal):
            counts[point] = counts.get(point, 0) + 1
    return sum(1 for v in counts.values() if v >= 2)


def solve_part_one(segments: list[Segment]) -> int:
    """Count overlaps considering only orthogonal lines.

    Args:
        segments: List of vent segments.

    Returns:
        Number of points with at least two overlapping horizontal/vertical lines.
    """
    return count_overlaps(segments, include_diagonal=False)


def solve_part_two(segments: list[Segment]) -> int:
    """Count overlaps including diagonal lines.

    Args:
        segments: List of vent segments.

    Returns:
        Number of points with at least two overlapping lines.
    """
    return count_overlaps(segments, include_diagonal=True)


class Puzzle(Solution[list[Segment]]):
    def parse(self, text: str) -> list[Segment]:
        """Parse the hydrothermal vent descriptions into line segments."""
        return parse_input(text)

    def part1(self, data: list[Segment]) -> int:
        """Count overlaps considering only orthogonal lines."""
        return solve_part_one(data)

    def part2(self, data: list[Segment]) -> int:
        """Count overlaps including diagonal lines."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=5, title="Hydrothermal Venture")
