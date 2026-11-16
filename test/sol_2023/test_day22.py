"""Examples for 2023 Day 22."""

from pathlib import Path

from src.sol_2023.day22 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day22.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 5


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 7
