"""Rope Bridge -- Advent of Code 2022 Day 9."""

from __future__ import annotations

from collections.abc import Iterable

from src.solution import Solution

Move = tuple[str, int]
Point = tuple[int, int]


def simulate(moves: Iterable[Move], length: int) -> int:
    """Count how many positions the rope tail visits.

    Args:
        moves: Sequence of move commands.
        length: Number of knots in the rope.

    Returns:
        Count of unique positions visited by the tail knot.
    """
    rope: list[list[int]] = [[0, 0] for _ in range(length)]
    visited: set[Point] = {(0, 0)}
    directions = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}

    for direction, count in moves:
        dx, dy = directions[direction]
        for _ in range(count):
            rope[0][0] += dx
            rope[0][1] += dy
            for i in range(1, length):
                hx, hy = rope[i - 1]
                tx, ty = rope[i]
                if max(abs(hx - tx), abs(hy - ty)) <= 1:
                    continue
                if hx != tx:
                    rope[i][0] += 1 if hx > tx else -1
                if hy != ty:
                    rope[i][1] += 1 if hy > ty else -1
            visited.add((rope[-1][0], rope[-1][1]))
    return len(visited)


type Data = list[Move]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[Move]:
        """Return list of (direction, steps)."""
        moves: list[Move] = []
        for line in text.strip().splitlines():
            if not line:
                continue
            direction, count = line.split()
            moves.append((direction, int(count)))
        return moves

    def part1(self, moves: Iterable[Move]) -> int:
        """Tail visits with two-knot rope."""
        return simulate(moves, length=2)

    def part2(self, moves: Iterable[Move]) -> int:
        """Tail visits with ten-knot rope."""
        return simulate(moves, length=10)


solution = Puzzle(year=2022, day=9, title="Rope Bridge")
