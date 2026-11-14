"""Day 8 example."""

from pathlib import Path

from src.sol_2015.day08 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day08.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 12


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 19
