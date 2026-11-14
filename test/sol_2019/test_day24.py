from pathlib import Path

from src.sol_2019.day24 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2019/day24.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 2129920


def test_part2() -> None:
    assert solution.recursive(solution.parse(EXAMPLE.read_text()), 10) == 99
