from src.sol_2016.day19 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("5")) == 3


def test_part2() -> None:
    assert solution.part2(solution.parse("5")) == 2
    assert [solution.part2(n) for n in range(1, 10)] == [1, 1, 3, 1, 2, 3, 5, 7, 9]
