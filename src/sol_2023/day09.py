"""2023 Day 9: Mirage Maintenance."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[list[int]]:
    """Return list of histories."""
    return [[int(x) for x in line.split()] for line in raw.strip().splitlines()]


def extrapolate(sequence: list[int]) -> tuple[int, int]:
    """Return next and previous values using successive differences.

    The input must reach an all-zero layer before differences become empty;
    this is the polynomial-sequence structure assumed by the puzzle.
    """
    layers = [sequence]
    while any(n != 0 for n in layers[-1]):
        prev = layers[-1]
        diff = [b - a for a, b in zip(prev, prev[1:], strict=False)]
        layers.append(diff)
    next_val = 0
    prev_val = 0
    for layer in reversed(layers):
        next_val = layer[-1] + next_val
        prev_val = layer[0] - prev_val
    return next_val, prev_val


def solve_part_one(histories: list[list[int]]) -> int:
    """Sum of next values."""
    return sum(extrapolate(history)[0] for history in histories)


def solve_part_two(histories: list[list[int]]) -> int:
    """Sum of previous values."""
    return sum(extrapolate(history)[1] for history in histories)


type Data = list[list[int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=9, title="Mirage Maintenance")
