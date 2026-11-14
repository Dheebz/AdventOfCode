from unittest.mock import patch

from src.sol_2019.day15 import solution


def test_part1() -> None:
    floor = {(0, 0), (1, 0), (2, 0), (2, 1)}
    with patch.object(type(solution), "explore", return_value=(floor, (2, 1))):
        assert solution.part1([]) == 3


def test_part2() -> None:
    floor = {(0, 0), (1, 0), (2, 0), (2, 1)}
    with patch.object(type(solution), "explore", return_value=(floor, (2, 1))):
        assert solution.part2([]) == 3
