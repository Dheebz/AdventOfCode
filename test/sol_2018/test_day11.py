from src.sol_2018.day11 import solution


def test_part1() -> None:
    assert solution.part1(18) == "33,45"
    assert solution.part1(42) == "21,61"


def test_part2() -> None:
    assert solution.part2(18) == "90,269,16"
