"""Password windows at the original and shifted positions."""

from pathlib import Path

import pytest

from src.sol_2026.day08 import password, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day08.txt"


def test_part1() -> None:
    assert (
        solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == "dceacbed"
    )


def test_part2() -> None:
    assert (
        solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == "edebcaac"
    )


@pytest.mark.parametrize("seed", ["ab", "abcde", "winter"])
def test_window_crosses_appended_blocks(seed: str) -> None:
    extended = seed
    for step in range(1, 30):
        extended += extended[step - 1 : 2 * step - 1][::-1]
    assert password(seed, 1, len(extended)) == extended
