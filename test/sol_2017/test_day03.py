import pytest

from src.sol_2017.day03 import solution


@pytest.mark.parametrize(("value", "expected"), [(1, 0), (12, 3), (23, 2), (1024, 31)])
def test_part1(value: int, expected: int) -> None:
    assert solution.part1(value) == expected


def test_part2() -> None:
    assert solution.part2(747) == 806
