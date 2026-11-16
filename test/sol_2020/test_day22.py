from pathlib import Path

from src.sol_2020.day22 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2020/day22.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 306


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 291
    assert solution.play(((43, 19), (2, 29, 14)), recursive=True)[0] == 1
