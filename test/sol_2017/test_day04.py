from src.sol_2017.day04 import solution


def test_part1() -> None:
    assert (
        solution.part1(
            solution.parse("aa bb cc dd ee\naa bb cc dd aa\naa bb cc dd aaa")
        )
        == 2
    )


def test_part2() -> None:
    assert (
        solution.part2(
            solution.parse(
                "abcde fghij\nabcde xyz ecdab\na ab abc abd abf abj\n"
                "iiii oiii ooii oooi oooo\noiii ioii iioi iiio"
            )
        )
        == 3
    )
