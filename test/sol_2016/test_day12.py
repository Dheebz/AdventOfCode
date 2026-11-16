"""Assembunny examples and optimization checks."""

from pathlib import Path

from src.sol_2016.assembunny import Machine, parse_program
from src.sol_2016.day12 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day12.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 42


def test_part2() -> None:
    assert solution.part2(solution.parse("cpy c a\ninc a")) == 2


def test_add_loop() -> None:
    program = parse_program("cpy 3 b\ninc a\ndec b\njnz b -2")
    assert Machine(program).run()["a"] == 3
