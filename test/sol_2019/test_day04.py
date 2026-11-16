from src.sol_2019.day04 import solution


def test_part1() -> None:
    assert solution.valid(111111, exact_pair=False)
    assert not solution.valid(223450, exact_pair=False)
    assert not solution.valid(123789, exact_pair=False)


def test_part2() -> None:
    assert solution.valid(112233, exact_pair=True)
    assert not solution.valid(123444, exact_pair=True)
    assert solution.valid(111122, exact_pair=True)
