from pathlib import Path

from src.sol_2015.day14 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day14.txt"


def test_part1() -> None:
    data = solution.parse(EXAMPLE.read_text())
    assert solution.winning_distance(data, 1000) == 1120
    assert solution.part1(data) == 2660


def test_part2() -> None:
    data = solution.parse(EXAMPLE.read_text())
    assert solution.winning_points(data, 1000) == 689
    assert solution.part2(data) == 1564
