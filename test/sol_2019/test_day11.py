from unittest.mock import patch

from src.sol_2019.day11 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("3,0,104,1,104,0,99")) == 1


def test_part2() -> None:
    glyph = (".##.", "#..#", "#..#", "####", "#..#", "#..#")
    panels = {
        (x, y): int(char == "#")
        for y, row in enumerate(glyph)
        for x, char in enumerate(row)
    }
    with patch.object(type(solution), "paint", return_value=(panels, set())):
        assert solution.part2([]) == "A"
