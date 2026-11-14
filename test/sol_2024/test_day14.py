"""Published examples for 2024 Day 14."""

from pathlib import Path

import pytest

from src.sol_2024.day14 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day14.txt"


def test_part1(monkeypatch: pytest.MonkeyPatch) -> None:
    from src.sol_2024 import day14

    monkeypatch.setattr(day14, "WIDTH", 11)
    monkeypatch.setattr(day14, "HEIGHT", 7)
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 12


def test_part2(monkeypatch: pytest.MonkeyPatch) -> None:
    from src.sol_2024 import day14

    monkeypatch.setattr(day14, "WIDTH", 11)
    monkeypatch.setattr(day14, "HEIGHT", 7)
    assert solution.part2(solution.parse("p=0,0 v=0,0")) == 0


def test_tree_time_uses_neighbor_density(monkeypatch: pytest.MonkeyPatch) -> None:
    from src.sol_2024 import day14

    monkeypatch.setattr(day14, "WIDTH", 11)
    monkeypatch.setattr(day14, "HEIGHT", 7)
    robots = solution.parse("p=0,0 v=1,0\np=2,0 v=0,0\np=4,0 v=-1,0")
    assert solution.part2(robots) == 1
