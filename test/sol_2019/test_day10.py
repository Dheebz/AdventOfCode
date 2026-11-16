from pathlib import Path

from src.sol_2019.day10 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2019/day10.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 8


def test_part2() -> None:
    points = solution.parse(".#.\n###\n.#.")
    station = solution.station(points)
    assert station == (1, 1)
    assert solution.vaporized(points, 1) == (1, 0)
    assert solution.vaporized(points, 2) == (2, 1)
