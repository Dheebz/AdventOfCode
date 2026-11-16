"""Published examples for 2022 Day 20."""

from pathlib import Path

import pytest

from src.sol_2022.day20 import mix, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2022/day20.txt"


def test_part1() -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert solution.part1(solution.parse(text)) == 3


def test_part2() -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert solution.part2(solution.parse(text)) == 1623178306


@pytest.mark.parametrize(
    ("values", "rounds", "expected"),
    [
        ([0, 1, 1, -2], 1, [0, -2, 1, 1]),
        ([0, -1, 2, -1, 2], 3, [0, -1, 2, 2, -1]),
        ([0, 0, 3, -3], 2, [3, -3, 0, 0]),
    ],
)
def test_mix_duplicates_and_negative_shifts(
    values: list[int], rounds: int, expected: list[int]
) -> None:
    assert mix(values, rounds) == expected
