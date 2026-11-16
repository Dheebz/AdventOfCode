"""Examples for 2023 Day 8."""

from pathlib import Path

from src.sol_2023.day08 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day08.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 2


def test_part2() -> None:
    text = (
        "LR\n"
        "\n"
        "11A = (11B, XXX)\n"
        "11B = (XXX, 11Z)\n"
        "11Z = (11B, XXX)\n"
        "22A = (22B, XXX)\n"
        "22B = (22C, 22C)\n"
        "22C = (22Z, 22Z)\n"
        "22Z = (22B, 22B)\n"
        "XXX = (XXX, XXX)"
    )
    assert solution.part2(solution.parse(text)) == 6
