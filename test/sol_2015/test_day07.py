"""Examples and circuit edge cases for Day 7."""

from pathlib import Path

import pytest

from src.sol_2015.day07 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2015/day07.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 72


def test_part2() -> None:
    assert solution.part2(solution.parse("1 -> b\nb LSHIFT 1 -> a")) == 4


@pytest.mark.parametrize(
    ("wire", "expected"),
    [
        ("d", 72),
        ("e", 507),
        ("f", 492),
        ("g", 114),
        ("h", 65412),
        ("i", 65079),
        ("x", 123),
        ("y", 456),
    ],
)
def test_signals(wire: str, expected: int) -> None:
    assert solution.signal(solution.parse(EXAMPLE.read_text()), wire) == expected


def test_16_bit_and_override_do_not_mutate_input() -> None:
    circuit = solution.parse("65535 -> b\nb LSHIFT 1 -> a")
    assert solution.part1(circuit) == 65534
    assert solution.part2(circuit) == 65532
    assert solution.part1(circuit) == 65534


@pytest.mark.parametrize("text", ["x -> a\na -> x", "missing -> a"])
def test_invalid_dependencies(text: str) -> None:
    with pytest.raises(ValueError):
        solution.part1(solution.parse(text))


@pytest.mark.parametrize(
    "text", ["x XOR y -> a", "1 -> a\n2 -> a", "1 -> A", "1 -> a extra"]
)
def test_invalid_instructions(text: str) -> None:
    with pytest.raises(ValueError):
        solution.parse(text)
