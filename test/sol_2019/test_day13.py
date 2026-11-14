from src.sol_2019.day13 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("104,1,104,2,104,2,99")) == 1


def test_part2() -> None:
    program = [2, 0, 0, 0, 104, -1, 104, 0, 104, 42, 99]
    assert solution.part2(program) == 42
