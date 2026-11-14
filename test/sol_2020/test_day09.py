from pathlib import Path

from src.sol_2020.day09 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2020/day09.txt"


def test_part1() -> None:
    assert solution.invalid(solution.parse(EXAMPLE.read_text()), 5) == 127


def test_part2() -> None:
    assert solution.weakness(solution.parse(EXAMPLE.read_text()), 127) == 62
