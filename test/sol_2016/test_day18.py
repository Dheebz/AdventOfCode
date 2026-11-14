from src.sol_2016.day18 import solution


def test_part1() -> None:
    assert solution.safe_tiles(solution.parse(".^^.^.^^^^"), 10) == 38


def test_part2() -> None:
    assert solution.safe_tiles(solution.parse("..^^."), 3) == 6
