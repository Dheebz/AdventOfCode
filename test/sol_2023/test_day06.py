"""Examples for 2023 Day 6."""

from pathlib import Path

import pytest

from src.sol_2023.day06 import count_ways, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2023/day06.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 288


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 71503


@pytest.mark.parametrize(
    ("time", "record", "expected"),
    [(7, 9, 4), (7, 12, 0), (8, 15, 1), (8, 16, 0), (7, -1, 8)],
)
def test_count_ways_boundaries(time: int, record: int, expected: int) -> None:
    assert count_ways(time, record) == expected


def test_count_ways_matches_brute_force_for_small_races() -> None:
    for time in range(21):
        for record in range(-1, time * time + 1):
            expected = sum(hold * (time - hold) > record for hold in range(time + 1))
            assert count_ways(time, record) == expected
