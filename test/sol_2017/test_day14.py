from src.sol_2017.day14 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("flqrgnkx")) == 8108


def test_part2() -> None:
    assert solution.part2(solution.parse("flqrgnkx")) == 1242
