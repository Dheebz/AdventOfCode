from src.sol_2015.day25 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("row 6, column 6")) == 27995004
    assert solution.part1((1, 1)) == 20151125


def test_part2() -> None:
    assert solution.part2((6, 6)) is None
