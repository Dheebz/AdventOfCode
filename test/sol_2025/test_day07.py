"""Tachyon beam and timeline example."""

from pathlib import Path

from src.sol_2025.day07 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2025/day07.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 21


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 40
