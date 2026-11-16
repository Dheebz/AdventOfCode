"""Examples for 2023 Day 20."""

from pathlib import Path

from src.sol_2023.day20 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day20.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 32000000


def test_part2() -> None:
    text = "broadcaster -> a\n%a -> con\n&con -> rx"
    assert solution.part2(solution.parse(text)) == 1
