"""Advent of Code 2024 Day 13: Claw Contraption."""

from __future__ import annotations

from collections.abc import Iterable

from src.solution import Solution

Machine = tuple[int, int, int, int, int, int]


def parse_input(raw: str, offset: int = 0) -> list[Machine]:
    """Parse the claw machine descriptions from the raw text.

    Args:
        raw: Input containing machine blocks separated by blank lines.
        offset: Optional offset added to the piston target coordinates.

    Returns:
        List of machine tuples (ax, ay, bx, by, px, py).
    """
    text = raw.strip()
    machines: list[Machine] = []
    for chunk in text.split("\n\n"):
        lines = chunk.splitlines()
        ax, ay = [int(x.split("+")[1]) for x in lines[0].split(", ")]
        bx, by = [int(x.split("+")[1]) for x in lines[1].split(", ")]
        px, py = [int(x.split("=")[1]) + offset for x in lines[2].split(", ")]
        machines.append((ax, ay, bx, by, px, py))
    return machines


def min_tokens_limited(machine: Machine) -> int | None:
    """Brute-force the minimum token cost respecting the 0-100 limit.

    Args:
        machine: Tuple containing thrust coefficients and target coordinates.

    Returns:
        Minimum token cost or None if no solution exists within the 0-100 bounds.
    """
    ax, ay, bx, by, px, py = machine
    best: int | None = None
    for a in range(101):
        for b in range(101):
            if ax * a + bx * b == px and ay * a + by * b == py:
                cost = 3 * a + b
                if best is None or cost < best:
                    best = cost
    return best


def min_tokens_exact(machine: Machine) -> int | None:
    """Solve the linear system exactly for non-negative integers.

    Cramer's rule finds the unique solution when the button vectors are
    independent. Degenerate parallel-vector systems are treated as unsolved,
    even when they could have solutions.

    Args:
        machine: Tuple describing the coefficients and target piston position.

    Returns:
        Minimum token cost if a valid solution exists; otherwise None.
    """
    ax, ay, bx, by, px, py = machine
    det = ax * by - ay * bx
    if det == 0:
        return None
    a_num = px * by - py * bx
    b_num = ax * py - ay * px
    if a_num % det or b_num % det:
        return None
    a = a_num // det
    b = b_num // det
    if a < 0 or b < 0:
        return None
    return 3 * a + b


def solve_part_one(machines: Iterable[Machine]) -> int:
    """Sum the minimum token cost per machine under the limited search.

    Args:
        machines: Iterable of machine tuples.

    Returns:
        Total cost using the bounded brute-force solver per machine.
    """
    return sum(cost for m in machines if (cost := min_tokens_limited(m)) is not None)


def solve_part_two(machines: Iterable[Machine]) -> int:
    """Sum the minimum token cost per machine using the exact solver.

    Args:
        machines: Iterable of machine tuples.

    Returns:
        Total cost using the algebraic solver per machine.
    """
    return sum(
        cost
        for ax, ay, bx, by, px, py in machines
        if (cost := min_tokens_exact((ax, ay, bx, by, px + 10**13, py + 10**13)))
        is not None
    )


class Puzzle(Solution[list[Machine]]):
    def parse(self, text: str) -> list[Machine]:
        return parse_input(text)

    def part1(self, data: list[Machine]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[Machine]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=13, title="Claw Contraption")
