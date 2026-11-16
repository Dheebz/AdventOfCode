"""2023 Day 5: If You Give A Seed A Fertilizer."""

from __future__ import annotations

from src.solution import Solution

RangeMap = list[tuple[int, int, int]]


def parse_input(raw: str) -> tuple[list[int], list[RangeMap]]:
    """Parse seeds and mapping tables."""
    blocks = raw.strip().split("\n\n")
    seeds = [int(x) for x in blocks[0].split()[1:]]
    maps: list[RangeMap] = []
    for block in blocks[1:]:
        lines = block.splitlines()[1:]
        ranges = []
        for line in lines:
            dest, src, length = (int(x) for x in line.split())
            ranges.append((dest, src, length))
        maps.append(ranges)
    return seeds, maps


def apply_maps(value: int, maps: list[RangeMap]) -> int:
    """Pass a single value through the chain of maps."""
    for table in maps:
        for dest, src, length in table:
            if src <= value < src + length:
                value = dest + (value - src)
                break
    return value


def solve_part_one(parsed: tuple[list[int], list[RangeMap]]) -> int:
    """Minimum location for individual seeds."""
    seeds, maps = parsed
    return min(apply_maps(seed, maps) for seed in seeds)


def solve_part_two(parsed: tuple[list[int], list[RangeMap]]) -> int:
    """Find the minimum location by transforming half-open seed ranges.

    Each matching rule maps its overlap immediately. Unmatched fragments are
    reconsidered against the table, preserving the first-matching-rule order;
    pieces matching no rule pass through unchanged.
    """
    seeds, maps = parsed
    ranges: list[tuple[int, int]] = []
    for i in range(0, len(seeds), 2):
        ranges.append((seeds[i], seeds[i] + seeds[i + 1]))

    for table in maps:
        new_ranges: list[tuple[int, int]] = []
        while ranges:
            start, end = ranges.pop()
            for dest, src, length in table:
                src_end = src + length
                if end <= src or start >= src_end:
                    continue
                overlap_start = max(start, src)
                overlap_end = min(end, src_end)
                new_start = dest + (overlap_start - src)
                new_end = dest + (overlap_end - src)
                new_ranges.append((new_start, new_end))
                if start < overlap_start:
                    ranges.append((start, overlap_start))
                if overlap_end < end:
                    ranges.append((overlap_end, end))
                break
            else:
                new_ranges.append((start, end))
        ranges = new_ranges
    return min(start for start, _ in ranges)


type Data = tuple[list[int], list[RangeMap]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=5, title="If You Give A Seed A Fertilizer")
