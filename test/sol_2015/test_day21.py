from src.sol_2015.day21 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("Hit Points: 12\nDamage: 7\nArmor: 2")) == 8


def test_part2() -> None:
    assert solution.part2((100, 8, 2)) == 158
