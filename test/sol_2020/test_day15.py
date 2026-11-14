from src.sol_2020.day15 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("0,3,6")) == 436


def test_part2() -> None:
    assert solution.spoken(solution.parse("0,3,6"), 10) == 0
    assert solution.spoken(solution.parse("1,3,1"), 4) == 2
