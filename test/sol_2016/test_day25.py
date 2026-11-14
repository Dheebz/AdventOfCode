from pathlib import Path

from src.sol_2016.day25 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day25.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 0
    assert not solution.is_clock(solution.parse("out 0\nout 0\njnz 1 -2"), 0)
    assert not solution.is_clock(solution.parse("out 0\njnz 1 0"), 0)


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) is None
