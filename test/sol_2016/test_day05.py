"""Door password examples."""

from src.sol_2016.day05 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("abc")) == "18f47a30"


def test_part2() -> None:
    assert solution.part2(solution.parse("abc")) == "05ace8e3"
