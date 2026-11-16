from src.sol_2019.day08 import solution


def test_part1() -> None:
    assert solution.layers("123456789012", 3, 2) == ["123456", "789012"]
    assert solution.part1("1" * 50 + "2" * 50 + "0" * 50) == 2500


def test_part2() -> None:
    assert solution.render(solution.parse("0222112222120000"), 2, 2) == (".#", "#.")
