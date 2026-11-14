from pathlib import Path

from src.sol_2018.day12 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2018/day12.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 325


def test_part2() -> None:
    assert (
        solution.part2(solution.parse("initial state: #\n\n.#... => #")) == 50000000000
    )
