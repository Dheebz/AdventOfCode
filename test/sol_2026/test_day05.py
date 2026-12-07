"""Examples and button behavior for the fancy microwave."""

from pathlib import Path

import pytest

from src.sol_2026.day05 import press, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day05.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 4268


def test_part2() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part2(data) == 35332647


def test_part2_ignores_values_that_exceed_the_display() -> None:
    assert solution.part2(solution.parse("[9]")) == 9 + 99 + 999 + 9999


@pytest.mark.parametrize(
    ("value", "button", "expected"),
    [
        (0, "3", 3),
        (3, "3", 33),
        (123, "*11", 1353),
        (118, "/7", 16),
        (101, "1->8", 808),
        (0, "0->8", 8),
        (123, "oct", 173),
        (26, "bksp", 2),
        (2, "bksp", 0),
    ],
)
def test_press(value: int, button: str, expected: int) -> None:
    assert press(value, button) == expected


@pytest.mark.parametrize("text", ["", "[foo]", "[/0]", "[1->12]", "9"])
def test_invalid_input(text: str) -> None:
    with pytest.raises(ValueError):
        solution.parse(text)
