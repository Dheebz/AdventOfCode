from src.sol_2017.day23 import solution


def test_part1() -> None:
    assert (
        solution.part1(solution.parse("set a 3\nmul a 2\nsub a 1\njnz a 2\nmul a 9"))
        == 1
    )


def test_part2() -> None:
    assert solution.part2(solution.parse("set h 2\nsub h -3")) == 5
