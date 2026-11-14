"""Published examples for 2021 Day 19."""

from pathlib import Path

from src.sol_2021.day19 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2021/day19.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 79


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 3621


def test_rotations_are_distinct() -> None:
    from src.sol_2021.day19 import all_rotations

    assert len(set(all_rotations((1, 2, 3)))) == 24
