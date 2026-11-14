from pathlib import Path

from src.sol_2018.day16 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day16.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 1


def test_part2() -> None:
    samples = [([0, 0, 0, 0], (0, 5, 0, 0), [5, 0, 0, 0])]
    assert solution.part2((samples, [(0, 9, 0, 0)])) == 9
