from pathlib import Path

from src.sol_2017.day21 import solution, variants

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2017/day21.txt"


def test_part1() -> None:
    assert solution.enhance(solution.parse(EXAMPLE.read_text()), 2) == 12


def test_part2() -> None:
    assert len(variants((".#.", "..#", "###"))) == 8
    assert solution.enhance(solution.parse(EXAMPLE.read_text()), 0) == 5
