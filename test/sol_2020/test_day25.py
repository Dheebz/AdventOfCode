from src.sol_2020.day25 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("5764801\n17807724")) == 14897079


def test_part2() -> None:
    assert solution.part2((5764801, 17807724)) is None
