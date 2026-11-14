from src.sol_2019.day22 import solution


def test_part1() -> None:
    a, b = solution.coefficients(
        solution.parse(
            "deal with increment 7\ndeal into new stack\ndeal into new stack"
        ),
        10,
    )
    assert [(a * i + b) % 10 for i in range(10)] == [0, 7, 4, 1, 8, 5, 2, 9, 6, 3]


def test_part2() -> None:
    data = solution.parse("cut 3\ndeal into new stack")
    a, b = solution.repeated(data, 11, 7)
    x = 5
    single_a, single_b = solution.coefficients(data, 11)
    for _ in range(7):
        x = (single_a * x + single_b) % 11
    assert (a * 5 + b) % 11 == x
