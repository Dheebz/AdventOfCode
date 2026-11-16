"""Published examples for 2022 Day 5."""

from pathlib import Path

from src.sol_2022.day05 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2022/day05.txt"


def test_part1() -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert solution.part1(solution.parse(text)) == "CMZ"


def test_part2() -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert solution.part2(solution.parse(text)) == "MCD"
