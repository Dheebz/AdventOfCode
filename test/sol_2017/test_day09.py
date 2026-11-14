import pytest

from src.sol_2017.day09 import solution


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("{}", 1),
        ("{{{}}}", 6),
        ("{{},{}}", 5),
        ("{{<ab>},{<ab>},{<ab>},{<ab>}}", 9),
        ("{{<!!>},{<!!>},{<!!>},{<!!>}}", 9),
    ],
)
def test_part1(text: str, expected: int) -> None:
    assert solution.part1(solution.parse(text)) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("<>", 0),
        ("<random characters>", 17),
        ("<<<<>", 3),
        ("<{!>}>", 2),
        ("<!!>", 0),
        ("<!!!>>", 0),
    ],
)
def test_part2(text: str, expected: int) -> None:
    assert solution.part2(solution.parse(text)) == expected
