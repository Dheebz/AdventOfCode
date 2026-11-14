from pathlib import Path

from src.sol_2018.day13 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day13.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == "7,3"


def test_part2() -> None:
    text = "/>-<\\  \n|   |  \n| /<+-\\\n| | | v\n\\>+</ |\n  |   ^\n  \\<->/"
    assert solution.part2(solution.parse(text)) == "6,4"
