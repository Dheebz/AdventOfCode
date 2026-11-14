from pathlib import Path

from src.sol_2016.assembunny import Machine, parse_program
from src.sol_2016.day23 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day23.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 3


def test_part2() -> None:
    program = solution.parse(
        "cpy 2 b\ncpy 3 c\ninc a\ndec c\njnz c -2\ndec b\njnz b -5"
    )
    assert solution.part2(program) == 18


def test_program_is_not_mutated() -> None:
    program = parse_program(EXAMPLE.read_text())
    assert Machine(program).run() == Machine(program).run()
