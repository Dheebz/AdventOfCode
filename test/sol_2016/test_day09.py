"""Decompression length examples."""

import pytest

from src.sol_2016.day09 import solution


@pytest.mark.parametrize(
    ("text", "length"),
    [("ADVENT", 6), ("A(1x5)BC", 7), ("(3x3)XYZ", 9), ("X(8x2)(3x3)ABCY", 18)],
)
def test_part1(text: str, length: int) -> None:
    assert solution.part1(solution.parse(text)) == length


@pytest.mark.parametrize(
    ("text", "length"),
    [
        ("(3x3)XYZ", 9),
        ("X(8x2)(3x3)ABCY", 20),
        ("(27x12)(20x12)(13x14)(7x10)(1x12)A", 241920),
    ],
)
def test_part2(text: str, length: int) -> None:
    assert solution.part2(solution.parse(text)) == length
