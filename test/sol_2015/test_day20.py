from src.sol_2015.day20 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("150")) == 8


def test_part2() -> None:
    assert solution.part2(solution.parse("150")) == 8
    assert solution.first_house(150, 11, 1) == 14
