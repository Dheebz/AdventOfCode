from src.sol_2016.day20 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("5-8\n0-2\n4-7")) == 3


def test_part2() -> None:
    assert solution.allowed(solution.parse("5-8\n0-2\n4-7"), 9) == [(3, 3), (9, 9)]
    assert solution.part2(solution.parse("0-4294967294")) == 1
