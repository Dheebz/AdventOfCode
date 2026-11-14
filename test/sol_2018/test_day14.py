import pytest

from src.sol_2018.day14 import solution


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("9", "5158916779"),
        ("5", "0124515891"),
        ("18", "9251071085"),
        ("2018", "5941429882"),
    ],
)
def test_part1(text: str, expected: str) -> None:
    assert solution.part1(solution.parse(text)) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [("51589", 9), ("01245", 5), ("92510", 18), ("59414", 2018), ("37", 0)],
)
def test_part2(text: str, expected: int) -> None:
    assert solution.part2(solution.parse(text)) == expected
