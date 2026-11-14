from pathlib import Path

from src.sol_2015.day18 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day18.txt"


def test_part1() -> None:
    assert solution.run(solution.parse(EXAMPLE.read_text()), 4) == 4
    assert solution.part1(solution.parse(".")) == 0


def test_part2() -> None:
    assert solution.run(solution.parse(EXAMPLE.read_text()), 5, stuck=True) == 17
    assert solution.part2(solution.parse(".")) == 1
