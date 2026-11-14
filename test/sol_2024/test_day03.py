"""Published examples for 2024 Day 3."""

from pathlib import Path

from src.sol_2024.day03 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day03.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 161


def test_part2() -> None:
    text = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"
    assert solution.part2(solution.parse(text)) == 48
