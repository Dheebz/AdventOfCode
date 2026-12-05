"""2026 Day 2 examples and waypoint ordering."""

from itertools import permutations, product
from pathlib import Path

import pytest

from src.sol_2026.day02 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day02.txt"


def test_parse() -> None:
    assert solution.parse("obbvb\n") == "obbvb"
    with pytest.raises(ValueError):
        solution.parse("ro x")


@pytest.mark.parametrize(
    ("program", "distance"),
    [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)],
)
def test_part1_examples(program: str, distance: int) -> None:
    assert solution.part1(solution.parse(program)) == distance


def test_part1() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part1(data) == 16


def test_part2() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part2(data) == 25


def test_part2_maximizes_all_short_programs() -> None:
    for length in range(1, 5):
        for colours in product("roygbv", repeat=length):
            program = "".join(colours)
            expected = max(
                solution.part1("".join(order)) for order in permutations(program)
            )
            assert solution.part2(program) == expected
