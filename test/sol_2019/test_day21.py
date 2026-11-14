from src.sol_2019.day21 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("104,300,99")) == 300


def test_part2() -> None:
    assert solution.part2(solution.parse("104,300,99")) == 300
