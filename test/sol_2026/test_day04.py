"""Examples and edge cases for the barcode printer."""

from pathlib import Path

import pytest

from src.sol_2026.day04 import shortest_pattern, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day04.txt"


def test_part1() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part1(data) == 16


def test_part2() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part2(data) == 29


@pytest.mark.parametrize(
    ("barcode", "expected"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
        ("r?b", 3),
        ("rgbrg", 3),
    ],
)
def test_shortest_pattern(barcode: str, expected: int) -> None:
    assert shortest_pattern(barcode) == expected


def test_part2_joins_barcode_boundaries() -> None:
    data = solution.parse("rg\nbr\ngb\n")
    assert solution.part1(data) == 6
    assert solution.part2(data) == 3


@pytest.mark.parametrize("text", ["", "r\n\ng", "rx"])
def test_invalid_input(text: str) -> None:
    with pytest.raises(ValueError):
        solution.parse(text)
