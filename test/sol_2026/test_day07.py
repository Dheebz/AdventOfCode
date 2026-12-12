"""The published shovel example, extended to place X via two clues."""

from pathlib import Path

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
