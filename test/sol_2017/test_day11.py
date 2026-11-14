import pytest

from src.sol_2017.day11 import solution


@pytest.mark.parametrize(
    ("text", "expected"),
    [("ne,ne,ne", 3), ("ne,ne,sw,sw", 0), ("ne,ne,s,s", 2), ("se,sw,se,sw,sw", 3)],
)
def test_part1(text: str, expected: int) -> None:
    assert solution.part1(solution.parse(text)) == expected


def test_part2() -> None:
    assert solution.part2(solution.parse("ne,ne,sw,sw")) == 2
