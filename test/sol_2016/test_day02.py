"""Bathroom keypad examples."""

from pathlib import Path

from src.sol_2016.day02 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day02.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == "1985"


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == "5DB3"
