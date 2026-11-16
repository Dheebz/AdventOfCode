"""Camp Cleanup -- Advent of Code 2022 Day 4."""

from __future__ import annotations

from src.solution import Solution

Section = tuple[int, int]


def contains(a: Section, b: Section) -> bool:
    """Determine whether section `a` completely contains section `b`.

    Args:
        a: Candidate container section as a (start, end) tuple.
        b: Section to test against `a`.

    Returns:
        True when `a` envelops `b`, False otherwise.
    """
    return a[0] <= b[0] and a[1] >= b[1]


def overlaps(a: Section, b: Section) -> bool:
    """Determine whether two sections overlap.

    Args:
        a: First section as a tuple of (start, end).
        b: Second section as a tuple of (start, end).

    Returns:
        True when any point lies in both sections, False otherwise.
    """
    return not (a[1] < b[0] or b[1] < a[0])


type Data = list[tuple[Section, Section]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[tuple[Section, Section]]:
        """Return list of assignment pairs."""
        pairs: list[tuple[Section, Section]] = []
        for line in text.strip().splitlines():
            if not line:
                continue
            first, second = line.split(",")
            a1, a2 = (int(x) for x in first.split("-"))
            b1, b2 = (int(x) for x in second.split("-"))
            pairs.append(((a1, a2), (b1, b2)))
        return pairs

    def part1(self, pairs: list[tuple[Section, Section]]) -> int:
        """Count assignment pairs where one range fully contains the other."""
        return sum(contains(a, b) or contains(b, a) for a, b in pairs)

    def part2(self, pairs: list[tuple[Section, Section]]) -> int:
        """Count assignment pairs that overlap."""
        return sum(overlaps(a, b) for a, b in pairs)


solution = Puzzle(year=2022, day=4, title="Camp Cleanup")
