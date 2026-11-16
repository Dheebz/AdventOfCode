import pytest

from src.sol_2017.day10 import knot_round, solution


def test_part1() -> None:
    numbers = list(range(5))
    knot_round(numbers, [3, 4, 1, 5], 0, 0)
    assert numbers[:2] == [3, 4]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", "a2582a3a0e66e6e86e3812dcb672a272"),
        ("AoC 2017", "33efeb34ea91902bb2f59c9920caa6cd"),
        ("1,2,3", "3efbe78a8d82f29979031a4aa0b16a9d"),
    ],
)
def test_part2(text: str, expected: str) -> None:
    assert solution.part2(solution.parse(text)) == expected
