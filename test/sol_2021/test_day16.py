"""Published examples for 2021 Day 16."""

from pathlib import Path

from src.sol_2021.day16 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2021/day16.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 20


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 1


def test_nested_packet_versions() -> None:
    assert solution.part1(solution.parse("8A004A801A8002F478")) == 16
    assert solution.part2(solution.parse("C200B40A82")) == 3
