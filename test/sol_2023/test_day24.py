"""Examples for 2023 Day 24."""

from itertools import combinations
from pathlib import Path

from src.sol_2023.day24 import intersects_2d, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day24.txt"


def test_part1() -> None:
    stones = solution.parse(EXAMPLE.read_text())
    assert sum(intersects_2d(a, b, 7, 27) for a, b in combinations(stones, 2)) == 2


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 47
