"""2023 Day 13: Point of Incidence."""

from __future__ import annotations

from src.solution import Solution

Pattern = list[str]


def parse_input(raw: str) -> list[Pattern]:
    """Return list of patterns."""
    return [block.splitlines() for block in raw.strip().split("\n\n")]


def mismatches_at(pattern: Pattern, line: int, vertical: bool) -> int:
    """Count mismatches mirrored across given line (between line-1 and line)."""
    mismatches = 0
    if vertical:
        width = len(pattern[0])
        for _r, row in enumerate(pattern):
            for offset in range(1, min(line, width - line) + 1):
                if row[line - offset] != row[line + offset - 1]:
                    mismatches += 1
    else:
        height = len(pattern)
        for offset in range(1, min(line, height - line) + 1):
            upper = pattern[line - offset]
            lower = pattern[line + offset - 1]
            mismatches += sum(1 for a, b in zip(upper, lower, strict=False) if a != b)
    return mismatches


def reflection_value(pattern: Pattern, smudges: int) -> int:
    """Find reflection score with exact smudges mismatching."""
    height = len(pattern)
    width = len(pattern[0])
    for line in range(1, height):
        if mismatches_at(pattern, line, vertical=False) == smudges:
            return 100 * line
    for line in range(1, width):
        if mismatches_at(pattern, line, vertical=True) == smudges:
            return line
    raise ValueError("No reflection found")


def solve_part_one(patterns: list[Pattern]) -> int:
    """Sum reflection scores with no smudges."""
    return sum(reflection_value(pattern, 0) for pattern in patterns)


def solve_part_two(patterns: list[Pattern]) -> int:
    """Sum reflection scores with exactly one smudge."""
    return sum(reflection_value(pattern, 1) for pattern in patterns)


type Data = list[Pattern]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=13, title="Point of Incidence")
