"""Published examples for 2022 Day 24."""

from pathlib import Path

from src.sol_2022.day24 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2022/day24.txt"


def test_part1() -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert solution.part1(solution.parse(text)) == 18


def test_part2() -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert solution.part2(solution.parse(text)) == 54
