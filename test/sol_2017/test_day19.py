from pathlib import Path

from src.sol_2017.day19 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2017/day19.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == "ABCDEF"


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 38
