"""Published examples for 2024 Day 11."""

from pathlib import Path

from src.sol_2024.day11 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day11.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 55312


def test_part2() -> None:
    assert (
        solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == 65601038650482
    )
