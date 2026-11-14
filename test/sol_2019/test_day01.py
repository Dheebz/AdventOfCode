from src.sol_2019.day01 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("12\n14\n1969\n100756")) == 34241


def test_part2() -> None:
    assert solution.part2(solution.parse("14\n1969\n100756")) == 51314
