from pathlib import Path

from src.sol_2015.day23 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day23.txt"


def test_part1() -> None:
    assert solution.run(solution.parse(EXAMPLE.read_text()))["a"] == 2
    assert solution.part1(solution.parse("inc b")) == 1


def test_part2() -> None:
    assert solution.part2(solution.parse("jio a, +2\ninc b\ninc b")) == 1
