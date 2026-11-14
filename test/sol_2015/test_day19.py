from pathlib import Path

from src.sol_2015.day19 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day19.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 4


def test_part2() -> None:
    data = solution.parse(EXAMPLE.read_text())
    assert solution.part2(data) == 3
    assert solution.part2((data[0], "HOHOHO")) == 6
