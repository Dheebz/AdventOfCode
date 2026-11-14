from pathlib import Path

from src.sol_2017.day18 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2017/day18.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 4


def test_part2() -> None:
    assert (
        solution.part2(
            solution.parse("snd 1\nsnd 2\nsnd p\nrcv a\nrcv b\nrcv c\nrcv d")
        )
        == 3
    )
