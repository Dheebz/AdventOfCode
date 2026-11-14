from src.sol_2020.day23 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("389125467")) == "67384529"


def test_part2() -> None:
    next_cup = solution.play(solution.parse("389125467"), 10, 9)
    labels = []
    cup = next_cup[1]
    while cup != 1:
        labels.append(str(cup))
        cup = next_cup[cup]
    assert "".join(labels) == "92658374"
