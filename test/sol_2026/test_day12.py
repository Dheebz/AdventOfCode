"""Unfathomable Workshop example."""

from pathlib import Path

from src.sol_2026.day12 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day12.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 19_472_200


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) is None
