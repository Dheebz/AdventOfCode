"""2026 Day 3 square counting."""

from itertools import combinations
from pathlib import Path

import pytest

from src.sol_2026.day03 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day03.txt"


def test_parse() -> None:
    assert solution.parse("#..\n..#\n") == {(0, 0), (2, 1)}
    for invalid in ("", "##\n#", ".x"):
        with pytest.raises(ValueError):
            solution.parse(invalid)


def test_part1() -> None:
    trees = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part1(trees) == 5


def test_part2() -> None:
    trees = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert solution.part2(trees) == 6


def test_rotated_square() -> None:
    trees = solution.parse("..#..\n.....\n#...#\n.....\n..#..\n")
    assert solution.part1(trees) == 0
    assert solution.part2(trees) == 1


def test_all_three_by_three_maps() -> None:
    points = [(x, y) for y in range(3) for x in range(3)]
    for mask in range(1 << len(points)):
        trees = {p for i, p in enumerate(points) if mask & (1 << i)}
        squares = []
        for corners in combinations(trees, 4):
            distances = sorted(
                (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
                for a, b in combinations(corners, 2)
            )
            if (
                distances[0]
                and distances == [distances[0]] * 4 + [2 * distances[0]] * 2
            ):
                squares.append(corners)
        aligned = sum(len({p[0] for p in square}) == 2 for square in squares)
        assert solution.part1(trees) == aligned
        assert solution.part2(trees) == len(squares)
