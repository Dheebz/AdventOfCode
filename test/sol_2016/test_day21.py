from pathlib import Path

from src.sol_2016.day21 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day21.txt"


def test_part1() -> None:
    assert solution.scramble(solution.parse(EXAMPLE.read_text()), "abcde") == "decab"


def test_part2() -> None:
    instructions = solution.parse(EXAMPLE.read_text())
    scrambled = solution.scramble(instructions, "abcdefgh")
    assert solution.unscramble(instructions, scrambled) == "abcdefgh"
