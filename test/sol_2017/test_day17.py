from src.sol_2017.day17 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("3")) == 638


def test_part2() -> None:
    assert solution.after_zero(solution.parse("3"), 9) == 9
