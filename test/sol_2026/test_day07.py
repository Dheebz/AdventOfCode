"""The published shovel example, extended to place X via two clues."""

from pathlib import Path

import pytest

from src.sol_2026.day07 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day07.txt"


def test_part1() -> None:
    assert (
        solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == "10185,13797"
    )


def test_part2() -> None:
    assert (
        solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == "10612,13697"
    )


def test_fractional_intermediate_coordinates() -> None:
    text = (
        "A is at 0,0\nB is at 1,3\nC is between A and B\n"
        "X is between C and Y\nY is between X and B\n"
    )
    assert solution.part2(solution.parse(text)) == "2/3,2"


def test_unanchored_target_has_no_unique_location() -> None:
    data = solution.parse("X is 1,2 from SHOVEL")
    assert solution.part1(data) is None
    assert solution.part2(data) is None


def test_conflicting_anchors_are_rejected() -> None:
    data = solution.parse("X is at 1,2\nX is at 1,3")
    with pytest.raises(ValueError, match="inconsistent"):
        solution.part2(data)
