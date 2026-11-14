from src.sol_2020.day18 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("1 + 2 * 3 + 4 * 5 + 6")) == 71
    assert solution.part1(solution.parse("1 + (2 * 3) + (4 * (5 + 6))")) == 51


def test_part2() -> None:
    assert solution.part2(solution.parse("1 + 2 * 3 + 4 * 5 + 6")) == 231
    assert solution.part2(solution.parse("2 * 3 + (4 * 5)")) == 46
