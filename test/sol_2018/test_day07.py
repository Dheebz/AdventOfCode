from pathlib import Path

from src.sol_2018.day07 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day07.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == "CABDFE"


def test_part2() -> None:
    assert solution.duration(solution.parse(EXAMPLE.read_text()), 2, 0) == 15
