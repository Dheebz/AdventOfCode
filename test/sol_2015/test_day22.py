from src.sol_2015.day22 import solution


def test_part1() -> None:
    assert solution.least_mana((13, 8), hp=10, mana=250) == 226
    assert solution.least_mana((14, 8), hp=10, mana=250) == 641
    assert solution.part1((4, 1)) == 53


def test_part2() -> None:
    assert solution.part2((4, 1)) == 53
