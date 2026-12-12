"""Robot shelter examples for both instruction modes."""

from pathlib import Path

import pytest

from src.sol_2026.day10 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day10.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 48384


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 11424


def test_robots_can_follow_into_vacated_tiles() -> None:
    data = solution.parse("@@SS\n")
    assert solution.part1(data) == 4
    assert solution.part2(data) == 2


def test_blocked_robot_stops_its_followers() -> None:
    (region,) = solution.parse(".@@@#\n")
    assert region.broadcast(region.robots, 2) == region.robots


def test_individual_routes_can_have_no_broadcast_solution() -> None:
    data = solution.parse("@S#S@")
    assert solution.part1(data) == 2
    with pytest.raises(ValueError, match="no shared command sequence"):
        solution.part2(data)
