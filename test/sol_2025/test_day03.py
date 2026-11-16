"""2025 Day 3 example."""

from pathlib import Path

from src.sol_2025.day03 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2025/day03.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 357


def test_part2() -> None:
    assert (
        solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == 3121910778619
    )
