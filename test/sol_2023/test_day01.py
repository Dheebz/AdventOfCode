"""Examples for 2023 Day 1."""

from pathlib import Path

from src.sol_2023.day01 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day01.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 142


def test_part2() -> None:
    text = (
        "two1nine\n"
        "eightwothree\n"
        "abcone2threexyz\n"
        "xtwone3four\n"
        "4nineeightseven2\n"
        "zoneight234\n"
        "7pqrstsixteen"
    )
    assert solution.part2(solution.parse(text)) == 281
