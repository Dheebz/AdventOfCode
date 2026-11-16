"""Triangle examples."""

from pathlib import Path

from src.sol_2016.day03 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day03.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse("5 10 25\n3 4 5")) == 1


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 6
