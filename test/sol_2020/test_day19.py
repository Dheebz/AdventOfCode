from pathlib import Path

from src.sol_2020.day19 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2020/day19.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 2


def test_part2() -> None:
    text = '0: 8 11\n8: 42\n11: 42 31\n42: "a"\n31: "b"\n\naab\naaab\naaabb\nab'
    assert solution.part2(solution.parse(text)) == 3
