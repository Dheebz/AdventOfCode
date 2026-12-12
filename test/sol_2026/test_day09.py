"""Partially repaired and single-loop circuit examples."""

from pathlib import Path

import pytest

from src.sol_2026.day09 import InvalidBoard, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day09.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 290521


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 662985


def test_undamaged_loop() -> None:
    board = solution.parse("F-7\n|#|\nL-J\n")
    assert solution.part1(board) == 50104
    assert solution.part2(board) == 50104


def test_reject_disjoint_loops() -> None:
    board = solution.parse("F7#F7\nLJ#LJ\n")
    assert solution.part1(board) == 148120
    with pytest.raises(InvalidBoard):
        solution.part2(board)
