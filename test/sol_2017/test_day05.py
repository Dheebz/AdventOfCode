from src.sol_2017.day05 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("0\n3\n0\n1\n-3")) == 5


def test_part2() -> None:
    assert solution.part2(solution.parse("0\n3\n0\n1\n-3")) == 10
