from src.sol_2016.day13 import solution


def test_part1() -> None:
    assert solution.distances(10, target=(7, 4))[(7, 4)] == 11


def test_part2() -> None:
    assert len(solution.distances(10, limit=0)) == 1
    assert len(solution.distances(10, limit=1)) == 3
