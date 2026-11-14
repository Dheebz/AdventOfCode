from pathlib import Path

from src.sol_2017.day02 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2017/day02.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse("5 1 9 5\n7 5 3\n2 4 6 8")) == 18


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 9
