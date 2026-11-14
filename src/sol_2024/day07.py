"""Advent of Code 2024 Day 07: Bridge Repair."""

from __future__ import annotations

from collections.abc import Iterable

from src.solution import Solution

Data = list[tuple[int, list[int]]]


def parse_input(raw: str) -> Data:
    """Parse the raw repair equations into targets and operand lists.

    Args:
        raw: Lines formatted as ``target: n1 n2 ...``.

    Returns:
        List of tuples where the first element is the target and the second is
        the associated sequence of numbers.
    """
    equations: list[tuple[int, list[int]]] = []
    for line in raw.strip().splitlines():
        left, right = line.split(":")
        target = int(left)
        numbers = [int(x) for x in right.strip().split()]
        equations.append((target, numbers))
    return equations


def can_make(target: int, numbers: list[int], allow_concat: bool) -> bool:
    """Explore whether the numbers can produce the target via +, * and concatenation.

    Args:
        target: Desired total.
        numbers: Sequence of digits to combine.
        allow_concat: Whether digit concatenation is permitted.

    Returns:
        True if the target can be constructed using the permitted operations.
    """
    stack: list[tuple[int, int]] = [(numbers[0], 1)]
    while stack:
        acc, idx = stack.pop()
        if idx == len(numbers):
            if acc == target:
                return True
            continue
        nxt = numbers[idx]
        stack.append((acc + nxt, idx + 1))
        stack.append((acc * nxt, idx + 1))
        if allow_concat:
            stack.append((int(f"{acc}{nxt}"), idx + 1))
    return False


def total_calibration(
    equations: Iterable[tuple[int, list[int]]],
    allow_concat: bool,
) -> int:
    """Sum the targets that can be calibrated under the given rules.

    Args:
        equations: Iterable of (target, digits) tuples.
        allow_concat: Whether concatenation is allowed.

    Returns:
        Sum of target values that can be constructed.
    """
    total = 0
    for target, numbers in equations:
        if can_make(target, numbers, allow_concat):
            total += target
    return total


def solve_part_one(data: Data) -> int:
    """Sum targets achievable without concatenation.

    Args:
        data: Parsed targets and digit sequences.

    Returns:
        Total of targets that can be formed without concatenating digits.
    """
    return total_calibration(data, False)


def solve_part_two(data: Data) -> int:
    """Sum targets achievable when concatenation is allowed.

    Args:
        data: Parsed targets and digit sequences.

    Returns:
        Total of targets that can be formed when concatenation is allowed.
    """
    return total_calibration(data, True)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=7, title="Bridge Repair")
