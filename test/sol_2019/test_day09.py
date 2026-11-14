from src.sol_2019.day09 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("109,1,203,2,204,2,99")) == 1


def test_part2() -> None:
    assert solution.part2(solution.parse("109,1,203,2,204,2,99")) == 2
