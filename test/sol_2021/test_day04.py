"""Published examples for 2021 Day 4."""

from pathlib import Path

from src.sol_2021.day04 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2021/day04.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 4512


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 1924
