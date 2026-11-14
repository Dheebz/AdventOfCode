from src.sol_2018.day05 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("dabAcCaCBAcCcaDA")) == 10


def test_part2() -> None:
    assert solution.part2(solution.parse("dabAcCaCBAcCcaDA")) == 4
