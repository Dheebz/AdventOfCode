"""Published examples for 2024 Day 24."""

from pathlib import Path

from src.sol_2024.day24 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day24.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 2024


def test_part2() -> None:
    text = "x00: 0\ny00: 0\n\nx00 XOR y00 -> z00\nx00 AND y00 -> z01\n"
    assert solution.part2(solution.parse(text)) == ""


def test_repairs_swapped_adder_outputs() -> None:
    text = (
        "x00: 0\nx01: 0\nx02: 0\ny00: 0\ny01: 0\ny02: 0\n\n"
        "x00 XOR y00 -> z00\nx00 AND y00 -> c01\n"
        "x01 XOR y01 -> p01\nx01 AND y01 -> g01\n"
        "p01 XOR c01 -> z01\np01 AND c01 -> t01\n"
        "g01 OR t01 -> c02\n"
        "x02 XOR y02 -> p02\nx02 AND y02 -> g02\n"
        "p02 XOR c02 -> z02\np02 AND c02 -> t02\n"
        "g02 OR t02 -> z03\n"
    )
    values, gates = solution.parse(text)
    for first, second in (("z01", "g02"), ("p01", "g02"), ("c02", "t01")):
        broken = gates.copy()
        broken[first], broken[second] = broken[second], broken[first]
        assert solution.part2((values, broken)) == ",".join(sorted((first, second)))
