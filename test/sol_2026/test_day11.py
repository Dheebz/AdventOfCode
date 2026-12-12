"""Warehouse program execution and inverse ranges."""

from pathlib import Path

from src.sol_2026.day11 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day11.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 3545


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 40


def test_comparison_is_strict() -> None:
    instructions = solution.parse("acc = 4052 - acc if acc > 2026\n")
    assert solution.part1(instructions) == 2026
    assert solution.part2(instructions) == 1


def test_count_large_ranges_without_enumerating_values() -> None:
    start = 2026
    lines = []
    for power in range(45):
        size = 1 << power
        lines.append(f"acc = acc + {size} if acc < {start}")
        start -= size
    assert solution.part2(solution.parse("\n".join(reversed(lines)))) == 1 << 45


def test_reverse_ranges_match_forward_execution() -> None:
    program = solution.parse(
        "acc = 4052 - acc if acc > 2026\n"
        "acc = acc + 3 if acc < 2026\n"
        "acc = 4052 - acc\n"
        "acc = acc + -2 if acc > 2026"
    )
    # Reflection preserves distance from 2026 and the additions change it by
    # at most five in total, so every possible starting value is in this range.
    matches = 0
    for start in range(2021, 2032):
        value = start
        for instruction in program:
            value = instruction.apply(value)
        matches += value == 2026
    assert solution.part2(program) == matches
