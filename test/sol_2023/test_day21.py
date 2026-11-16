"""Examples for 2023 Day 21."""

from pathlib import Path

from src.sol_2023.day21 import finite_reachable, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day21.txt"


def test_part1() -> None:
    grid, start = solution.parse(EXAMPLE.read_text())
    assert finite_reachable(grid, start, 6) == 16


def test_part2() -> None:
    text = "...\n.S.\n..."
    assert solution.part2(solution.parse(text)) == 26501366**2
