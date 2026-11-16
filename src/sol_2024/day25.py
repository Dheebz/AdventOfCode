"""Advent of Code 2024 Day 25: Code Chronicle."""

from __future__ import annotations

from typing import cast

from src.solution import Solution

Shape = tuple[int, int, int, int, int]


def parse_input(raw: str) -> tuple[list[Shape], list[Shape]]:
    """Parse lock and key shapes from the input grid blocks.

    Args:
        raw: Complete puzzle input divided into lock/key blocks.

    Returns:
        Tuple with the list of lock shapes and the list of key shapes.
    """
    locks: list[Shape] = []
    keys: list[Shape] = []
    blocks = raw.strip().split("\n\n")
    for block in blocks:
        lines = block.splitlines()
        cols = list(zip(*lines, strict=False))
        heights = [col.count("#") - 1 for col in cols]
        shape = cast(Shape, tuple(heights))
        if lines[0].count("#") == len(lines[0]):
            locks.append(shape)
        else:
            keys.append(shape)
    return locks, keys


def fits(lock: Shape, key: Shape) -> bool:
    """Determine whether a key fits inside a specific lock.

    Args:
        lock: Tuple describing column heights of a lock.
        key: Tuple describing column heights of a key.

    Returns:
        True if every column sum is at most 5.
    """
    return all(
        lock_val + key_val <= 5 for lock_val, key_val in zip(lock, key, strict=False)
    )


def solve_part_one(data: tuple[list[Shape], list[Shape]]) -> int:
    """Count how many lock/key pairs pair successfully.

    Args:
        data: Parsed lock and key shapes.

    Returns:
        Total count of successful fits.
    """
    locks, keys = data
    total = 0
    for lock in locks:
        for key in keys:
            if fits(lock, key):
                total += 1
    return total


def solve_part_two(data: tuple[list[Shape], list[Shape]]) -> str:
    """Return the holiday message for part two.

    Args:
        data: Ignored; part two has a fixed answer.

    Returns:
        Festive string.
    """
    return "Merry Christmas!"


class Puzzle(Solution[tuple[list[Shape], list[Shape]]]):
    def parse(self, text: str) -> tuple[list[Shape], list[Shape]]:
        return parse_input(text)

    def part1(self, data: tuple[list[Shape], list[Shape]]) -> int:
        return solve_part_one(data)

    def part2(self, data: tuple[list[Shape], list[Shape]]) -> str:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=25, title="Code Chronicle")
