"""2026 Day 1 example and frequency selection."""

from pathlib import Path

import pytest

from src.sol_2026.day01 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day01.txt"


def test_parse() -> None:
    assert list(solution.parse("57\n55\n57\n")) == [57, 55, 57]


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 186276


def test_part2(capsys: pytest.CaptureFixture[str]) -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 193050
    assert capsys.readouterr().out == ""


def test_selection_size() -> None:
    data = [2, 2, 2, 3, 3, 5]
    assert solution.part1(iter(data), size=2) == 6
    assert solution.part2(iter(data), size=2) == 15


def test_selecting_no_values_returns_empty_product() -> None:
    assert solution.part1([2, 2, 3], size=0) == 1
    assert solution.part2([2, 2, 3], size=0) == 1
