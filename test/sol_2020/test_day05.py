from src.sol_2020.day05 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("BFFFBBFRRR\nFFFBBBFRRR\nBBFFBBFRLL")) == 820


def test_part2() -> None:
    assert solution.part2([10, 11, 13, 14]) == 12
