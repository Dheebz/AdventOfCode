from src.sol_2017.day15 import solution


def test_part1() -> None:
    assert solution.judge((65, 8921), 5, picky=False) == 1


def test_part2() -> None:
    assert solution.judge((65, 8921), 1056, picky=True) == 1
