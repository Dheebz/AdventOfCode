import pytest

from src.sol_2017.day01 import solution


@pytest.mark.parametrize(
    ("text", "expected"), [("1122", 3), ("1111", 4), ("1234", 0), ("91212129", 9)]
)
def test_part1(text: str, expected: int) -> None:
    assert solution.part1(solution.parse(text)) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [("1212", 6), ("1221", 0), ("123425", 4), ("123123", 12), ("12131415", 4)],
)
def test_part2(text: str, expected: int) -> None:
    assert solution.part2(solution.parse(text)) == expected
