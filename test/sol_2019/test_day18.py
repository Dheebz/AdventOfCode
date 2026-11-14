from src.sol_2019.day18 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("#########\n#b.A.@.a#\n#########")) == 8
    text = (
        "########################\n#f.D.E.e.C.b.A.@.a.B.c.#\n"
        "######################.#\n#d.....................#\n########################"
    )
    assert solution.part1(solution.parse(text)) == 86


def test_part2() -> None:
    text = "#######\n#a.#Cd#\n##...##\n##.@.##\n##...##\n#cB#Ab#\n#######"
    assert solution.part2(solution.parse(text)) == 8
