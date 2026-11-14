import pytest

from src.sol_2018.day09 import solution


@pytest.mark.parametrize(
    ("players", "last", "expected"), [(9, 25, 32), (10, 1618, 8317), (13, 7999, 146373)]
)
def test_part1(players: int, last: int, expected: int) -> None:
    assert solution.part1((players, last)) == expected


def test_part2() -> None:
    assert solution.part2((9, 1)) == solution.high_score(9, 100)
