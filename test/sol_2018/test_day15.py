from pathlib import Path

from src.sol_2018.day15 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day15.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 27730


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 4988
