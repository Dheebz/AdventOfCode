from src.sol_2020.day17 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse(".#.\n..#\n###")) == 112


def test_part2() -> None:
    assert solution.part2(solution.parse(".#.\n..#\n###")) == 848
