from src.sol_2017.day22 import solution


def test_part1() -> None:
    assert solution.bursts(solution.parse("..#\n#..\n..."), 70, evolved=False) == 41
    assert solution.part1(solution.parse("..#\n#..\n...")) == 5587


def test_part2() -> None:
    assert solution.bursts(solution.parse("..#\n#..\n..."), 100, evolved=True) == 26
