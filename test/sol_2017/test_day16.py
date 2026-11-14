from src.sol_2017.day16 import solution


def test_part1() -> None:
    assert solution.dance(solution.parse("s1,x3/4,pe/b"), "abcde", 1) == "baedc"


def test_part2() -> None:
    assert solution.dance(solution.parse("s1,x3/4,pe/b"), "abcde", 2) == "ceadb"
    assert solution.dance(solution.parse("s1,x3/4,pe/b"), "abcde", 4) == "abcde"
