"""Published sensor example using its smaller search area."""

from pathlib import Path

from src.sol_2022.day15 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2022/day15.txt"


def test_part1() -> None:
    assert solution.excluded(solution.parse(EXAMPLE.read_text()), 10) == 26


def test_part2() -> None:
    assert (
        solution.tuning_frequency(solution.parse(EXAMPLE.read_text()), 20) == 56000011
    )
