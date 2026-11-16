"""Published examples for 2024 Day 12."""

from pathlib import Path

from src.sol_2024.day12 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day12.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 1930


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 1206


def test_sides_do_not_join_opposite_facing_edges() -> None:
    grid = "EEEEE\nEXXXX\nEEEEE\nEXXXX\nEEEEE\n"
    assert solution.part2(solution.parse(grid)) == 236
    grid = "AAAAAA\nAAABBA\nAAABBA\nABBAAA\nABBAAA\nAAAAAA\n"
    assert solution.part2(solution.parse(grid)) == 368
