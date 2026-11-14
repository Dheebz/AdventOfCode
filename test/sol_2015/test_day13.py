"""Day 13 seating example."""

from pathlib import Path

from src.sol_2015.day13 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day13.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 330


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 286
