"""Day 11 password examples."""

from src.sol_2015.day11 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("abcdefgh")) == "abcdffaa"
    assert solution.part1(solution.parse("ghijklmn")) == "ghjaabcc"


def test_part2() -> None:
    assert solution.part2(solution.parse("abcdefgh")) == "abcdffbb"
