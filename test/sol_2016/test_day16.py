from src.sol_2016.day16 import solution


def test_part1() -> None:
    assert solution.checksum(solution.parse("10000"), 20) == "01100"


def test_part2() -> None:
    assert solution.checksum(solution.parse("1"), 3) == "100"
