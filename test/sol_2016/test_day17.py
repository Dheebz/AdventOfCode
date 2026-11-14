from src.sol_2016.day17 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("ihgpwlah")) == "DDRRRD"


def test_part2() -> None:
    assert solution.part2(solution.parse("ihgpwlah")) == 370
