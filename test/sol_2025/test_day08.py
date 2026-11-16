"""Junction box example."""

from math import prod
from pathlib import Path

from src.sol_2025.day08 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2025/day08.txt"


def test_part1() -> None:
    assert prod(solution.connect(solution.parse(EXAMPLE.read_text()), 10)[0][:3]) == 40


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 25272
