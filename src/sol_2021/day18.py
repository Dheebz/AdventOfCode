"""Snailfish -- Advent of Code 2021 Day 18."""

from __future__ import annotations

import ast
import copy

from src.solution import Solution

type Snail = int | list[Snail]


def parse_input(raw: str) -> list[Snail]:
    """Parse snailfish numbers from the input.

    Args:
        raw: Multiline text where each line is a snailfish number.

    Returns:
        List of parsed snailfish numbers.
    """
    return [ast.literal_eval(line) for line in raw.strip().splitlines() if line.strip()]


def add_to_leftmost(snail: Snail, value: int) -> Snail:
    """Add a value to the leftmost regular number in a snailfish number.

    Args:
        snail: Snailfish number to modify.
        value: Value to propagate to the leftmost element.

    Returns:
        Updated snailfish number.
    """
    if isinstance(snail, int):
        return snail + value
    return [add_to_leftmost(snail[0], value), snail[1]]


def add_to_rightmost(snail: Snail, value: int) -> Snail:
    """Add a value to the rightmost regular number in a snailfish number.

    Args:
        snail: Snailfish number to modify.
        value: Value to propagate to the rightmost element.

    Returns:
        Updated snailfish number.
    """
    if isinstance(snail, int):
        return snail + value
    return [snail[0], add_to_rightmost(snail[1], value)]


def explode(snail: Snail, depth: int = 0) -> tuple[bool, Snail, int, int]:
    """Perform a single explode operation if possible.

    Args:
        snail: Snailfish number to inspect.
        depth: Current depth in the nesting.

    Returns:
        Tuple indicating (changed, new_snail, add_left, add_right).
    """
    if isinstance(snail, int):
        return False, snail, 0, 0
    left, right = snail
    if depth >= 4 and isinstance(left, int) and isinstance(right, int):
        return True, 0, left, right

    changed, new_left, add_left, add_right = explode(left, depth + 1)
    if changed:
        new_right = add_to_leftmost(right, add_right)
        return True, [new_left, new_right], add_left, 0

    changed, new_right, add_left, add_right = explode(right, depth + 1)
    if changed:
        new_left = add_to_rightmost(left, add_left)
        return True, [new_left, new_right], 0, add_right

    return False, snail, 0, 0


def split(snail: Snail) -> tuple[bool, Snail]:
    """Split the snailfish number if any regular number is >= 10.

    Args:
        snail: Snailfish number to process.

    Returns:
        Tuple indicating (changed, new_snail).
    """
    if isinstance(snail, int):
        if snail >= 10:
            left = snail // 2
            right = snail - left
            return True, [left, right]
        return False, snail
    left, right = snail
    changed, new_left = split(left)
    if changed:
        return True, [new_left, right]
    changed, new_right = split(right)
    if changed:
        return True, [left, new_right]
    return False, snail


def reduce_snail(snail: Snail) -> Snail:
    """Reduce a snailfish number by repeatedly exploding then splitting.

    Args:
        snail: Snailfish number to reduce.

    Returns:
        Fully reduced snailfish number.
    """
    while True:
        changed, snail, _, _ = explode(snail)
        if changed:
            continue
        changed, snail = split(snail)
        if not changed:
            break
    return snail


def add_snails(a: Snail, b: Snail) -> Snail:
    """Add two snailfish numbers and reduce the result.

    Args:
        a: Left operand.
        b: Right operand.

    Returns:
        Reduced sum.
    """
    return reduce_snail([a, b])


def magnitude(snail: Snail) -> int:
    """Compute the magnitude of a snailfish number.

    Args:
        snail: Snailfish number.

    Returns:
        Magnitude value computed recursively.
    """
    if isinstance(snail, int):
        return snail
    left, right = snail
    return 3 * magnitude(left) + 2 * magnitude(right)


def solve_part_one(numbers: list[Snail]) -> int:
    """Compute the magnitude of the final snailfish sum.

    Args:
        numbers: Parsed snailfish numbers.

    Returns:
        Magnitude of the reduced sum.
    """
    total = copy.deepcopy(numbers[0])
    for number in numbers[1:]:
        total = add_snails(total, copy.deepcopy(number))
    return magnitude(total)


def solve_part_two(numbers: list[Snail]) -> int:
    """Find the largest magnitude of any ordered pair sum.

    Args:
        numbers: Parsed snailfish numbers.

    Returns:
        Maximum magnitude from adding two distinct numbers.
    """
    max_mag = 0
    for i, first in enumerate(numbers):
        for j, second in enumerate(numbers):
            if i == j:
                continue
            result = add_snails(copy.deepcopy(first), copy.deepcopy(second))
            max_mag = max(max_mag, magnitude(result))
    return max_mag


class Puzzle(Solution[list[Snail]]):
    def parse(self, text: str) -> list[Snail]:
        """Parse snailfish numbers from the input."""
        return parse_input(text)

    def part1(self, data: list[Snail]) -> int:
        """Compute the magnitude of the final snailfish sum."""
        return solve_part_one(data)

    def part2(self, data: list[Snail]) -> int:
        """Find the largest magnitude of any ordered pair sum."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=18, title="Snailfish")
