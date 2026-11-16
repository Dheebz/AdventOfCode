from src.sol_2019.day03 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("R8,U5,L5,D3\nU7,R6,D4,L4")) == 6


def test_part2() -> None:
    assert solution.part2(solution.parse("R8,U5,L5,D3\nU7,R6,D4,L4")) == 30
