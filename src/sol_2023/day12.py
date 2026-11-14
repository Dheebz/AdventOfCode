"""2023 Day 12: Hot Springs."""

from __future__ import annotations

from functools import cache

from src.solution import Solution

Record = tuple[str, tuple[int, ...]]


def parse_input(raw: str) -> list[Record]:
    """Return list of (pattern, groups)."""
    records: list[Record] = []
    for line in raw.strip().splitlines():
        pattern, groups_str = line.split()
        groups = tuple(int(x) for x in groups_str.split(","))
        records.append((pattern, groups))
    return records


def count_arrangements(pattern: str, groups: tuple[int, ...]) -> int:
    """Count valid arrangements for a single pattern.

    Cached states record the input position, current group, and length of the
    open damaged run. A separator may close a run only at its required length.
    """

    @cache
    def helper(i: int, gi: int, run: int) -> int:
        if i == len(pattern):
            if gi == len(groups) and run == 0:
                return 1
            if gi == len(groups) - 1 and run == groups[-1]:
                return 1
            return 0

        total = 0
        ch = pattern[i]
        for opt in (".", "#") if ch == "?" else (ch,):
            if opt == "#":
                total += helper(i + 1, gi, run + 1)
            else:
                if run == 0:
                    total += helper(i + 1, gi, 0)
                elif gi < len(groups) and run == groups[gi]:
                    total += helper(i + 1, gi + 1, 0)
        return total

    return helper(0, 0, 0)


def solve_part_one(records: list[Record]) -> int:
    """Total arrangements without expansion."""
    return sum(count_arrangements(pattern, groups) for pattern, groups in records)


def solve_part_two(records: list[Record]) -> int:
    """Total arrangements with fivefold expansion."""
    total = 0
    for pattern, groups in records:
        expanded_pattern = "?".join([pattern] * 5)
        expanded_groups = groups * 5
        total += count_arrangements(expanded_pattern, expanded_groups)
    return total


type Data = list[Record]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=12, title="Hot Springs")
