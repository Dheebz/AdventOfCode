"""Bot routing example."""

from pathlib import Path

from src.sol_2016.day10 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day10.txt"


def test_part1() -> None:
    comparisons, _ = solution.run(solution.parse(EXAMPLE.read_text()))
    assert (2, 2, 5) in comparisons
    assert (
        solution.part1(
            solution.parse(
                "value 17 goes to bot 2\nvalue 61 goes to bot 2\n"
                "bot 2 gives low to output 0 and high to output 1"
            )
        )
        == 2
    )


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 30
