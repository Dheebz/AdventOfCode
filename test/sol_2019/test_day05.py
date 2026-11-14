from src.sol_2019.day05 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("3,0,4,0,99")) == 1


def test_part2() -> None:
    assert solution.part2(solution.parse("3,0,4,0,99")) == 5
