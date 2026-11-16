"""Published examples for 2021 Day 20."""

from pathlib import Path

from src.sol_2021.day20 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2021/day20.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 35


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 3351


def test_uniform_background_can_remain_dark() -> None:
    data = solution.parse("." * 512 + "\n\n.\n")
    assert solution.part1(data) == 0
    assert solution.part2(data) == 0


def test_infinite_lit_background_is_rejected() -> None:
    import pytest

    from src.sol_2021.day20 import enhance

    with pytest.raises(ValueError, match="infinitely many"):
        enhance("#" * 512, {(0, 0)}, 2)
