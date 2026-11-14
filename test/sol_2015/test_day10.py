"""Day 10 examples."""

from src.sol_2015.day10 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("1")) == 82350


def test_part2() -> None:
    assert solution.part2(solution.parse("1")) == 1166642


def test_five_rounds() -> None:
    assert solution.length_after("1", 5) == 6
