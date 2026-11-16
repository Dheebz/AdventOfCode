"""Published examples for 2024 Day 22."""

from pathlib import Path

from src.sol_2024.day22 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day22.txt"


def test_part1() -> None:
    assert (
        solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 37327623
    )


def test_part2() -> None:
    assert solution.part2(solution.parse("1\n2\n3\n2024\n")) == 23
