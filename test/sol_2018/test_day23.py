from pathlib import Path

from src.sol_2018.day23 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day23.txt"


def test_part1() -> None:
    text = (
        "pos=<0,0,0>, r=4\npos=<1,0,0>, r=1\npos=<4,0,0>, r=3\n"
        "pos=<0,2,0>, r=1\npos=<0,5,0>, r=3\npos=<0,0,3>, r=1\n"
        "pos=<1,1,1>, r=1\npos=<1,1,2>, r=1\npos=<1,3,1>, r=1"
    )
    assert solution.part1(solution.parse(text)) == 7


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 36
