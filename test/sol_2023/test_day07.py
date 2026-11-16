"""Examples for 2023 Day 7."""

from pathlib import Path

from src.sol_2023.day07 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day07.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 6440


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 5905
