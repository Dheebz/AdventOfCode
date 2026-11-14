"""TLS and SSL examples."""

from pathlib import Path

from src.sol_2016.day07 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day07.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 2


def test_part2() -> None:
    assert (
        solution.part2(
            solution.parse("aba[bab]xyz\nxyx[xyx]xyx\naaa[kek]eke\nzazbz[bzb]cdb")
        )
        == 3
    )
