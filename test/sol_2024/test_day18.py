"""Published examples for 2024 Day 18."""

from pathlib import Path

import pytest

from src.sol_2024.day18 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day18.txt"


def test_part1(monkeypatch: pytest.MonkeyPatch) -> None:
    from src.sol_2024 import day18

    monkeypatch.setattr(day18, "GRID_SIZE", 7)
    data = solution.parse(EXAMPLE.read_text())
    assert day18.shortest_path(set(data[:12])) == 22


def test_part2(monkeypatch: pytest.MonkeyPatch) -> None:
    from src.sol_2024 import day18

    monkeypatch.setattr(day18, "GRID_SIZE", 7)
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == "6,1"
