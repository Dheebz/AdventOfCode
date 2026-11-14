from pathlib import Path

from src.sol_2017.day20 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2017/day20.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 0


def test_part2() -> None:
    text = (
        "p=<-6,0,0>, v=<3,0,0>, a=<0,0,0>\n"
        "p=<-4,0,0>, v=<2,0,0>, a=<0,0,0>\n"
        "p=<-2,0,0>, v=<1,0,0>, a=<0,0,0>\n"
        "p=<3,0,0>, v=<-1,0,0>, a=<0,0,0>"
    )
    assert solution.part2(solution.parse(text)) == 1
