"""Published examples for 2024 Day 5."""

from pathlib import Path

from src.sol_2024.day05 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day05.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 143


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 123
