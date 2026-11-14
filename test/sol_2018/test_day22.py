from src.sol_2018.day22 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("depth: 510\ntarget: 10,10")) == 114


def test_part2() -> None:
    assert solution.part2(solution.parse("depth: 510\ntarget: 10,10")) == 45
