"""Published examples for 2024 Day 9."""

from pathlib import Path

from src.sol_2024.day09 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day09.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 1928


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 2858


def test_zero_length_files_keep_ids_and_merge_free_space() -> None:
    # Two empty files still reserve IDs 0 and 1; their free spans touch.
    data = solution.parse("01012")
    assert solution.part1(data) == 2
    assert solution.part2(data) == 2
