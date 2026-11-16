"""Examples for 2023 Day 19."""

from pathlib import Path

from src.sol_2023.day19 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day19.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 19114


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 167409079868000
