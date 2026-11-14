from src.sol_2017.day06 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("0 2 7 0")) == 5


def test_part2() -> None:
    assert solution.part2(solution.parse("0 2 7 0")) == 4
