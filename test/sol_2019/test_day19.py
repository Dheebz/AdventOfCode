from unittest.mock import patch

from src.sol_2019.day19 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("3,0,3,1,104,1,99")) == 2500


def test_part2() -> None:
    with patch.object(type(solution), "beam", return_value=1):
        assert solution.part2([]) == 0
