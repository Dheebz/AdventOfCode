from pathlib import Path

from src.sol_2020.day14 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2020/day14.txt"


def test_part1() -> None:
    text = (
        "mask = XXXXXXXXXXXXXXXXXXXXXXXXXXXXX1XXXX0X\n"
        "mem[8] = 11\nmem[7] = 101\nmem[8] = 0"
    )
    assert solution.part1(solution.parse(text)) == 165


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 208
