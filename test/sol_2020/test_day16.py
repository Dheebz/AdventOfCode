from pathlib import Path

from src.sol_2020.day16 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2020/day16.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 71


def test_part2() -> None:
    text = (
        "departure class: 0-1 or 4-19\nrow: 0-5 or 8-19\n"
        "seat: 0-13 or 16-19\n\nyour ticket:\n11,12,13\n"
        "\nnearby tickets:\n3,9,18\n15,1,5\n5,14,9"
    )
    assert solution.part2(solution.parse(text)) == 12
