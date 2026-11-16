"""Published examples for 2024 Day 20."""

from pathlib import Path

from src.sol_2024.day20 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2024/day20.txt"


def test_part1() -> None:
    from src.sol_2024.day20 import count_cheats

    data = solution.parse(EXAMPLE.read_text())
    assert count_cheats(*data, max_cheat=2, threshold=2) == 44


def test_part2() -> None:
    from src.sol_2024.day20 import count_cheats

    data = solution.parse(EXAMPLE.read_text())
    assert count_cheats(*data, max_cheat=20, threshold=50) == 285
