from pathlib import Path

from src.sol_2018.day06 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day06.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 17


def test_part2() -> None:
    assert solution.safe_region(solution.parse(EXAMPLE.read_text()), 32) == 16
