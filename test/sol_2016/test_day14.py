"""One-time pad examples."""

from src.sol_2016.day14 import solution


def test_part1() -> None:
    assert solution.key_index(solution.parse("abc"), keys=1) == 39
    assert solution.part1(solution.parse("abc")) == 22728


def test_part2() -> None:
    assert solution.key_index(solution.parse("abc"), stretching=2016, keys=1) == 10
