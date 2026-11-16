"""Published examples for 2024 Day 17."""

from pathlib import Path

from src.sol_2024.day17 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day17.txt"


def test_part1() -> None:
    assert (
        solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == "4,6,3,5,6,3,5,2,1,0"
    )


def test_part2() -> None:
    text = "Register A: 2024\nRegister B: 0\nRegister C: 0\n\nProgram: 0,3,5,4,3,0\n"
    assert solution.part2(solution.parse(text)) == 117440
