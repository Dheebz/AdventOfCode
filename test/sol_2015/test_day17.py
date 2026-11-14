from pathlib import Path

from src.sol_2015.day17 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day17.txt"


def test_part1() -> None:
    assert sum(solution.counts(solution.parse(EXAMPLE.read_text()), 25).values()) == 4
    assert solution.part1([100, 50, 150]) == 2


def test_part2() -> None:
    assert solution.counts(solution.parse(EXAMPLE.read_text()), 25)[2] == 3
    assert solution.part2([100, 50, 150]) == 1
