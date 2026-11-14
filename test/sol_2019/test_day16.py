from src.sol_2019.day16 import solution


def test_part1() -> None:
    assert (
        solution.part1(solution.parse("80871224585914546619083218645595")) == "24176176"
    )


def test_part2() -> None:
    assert (
        solution.part2(solution.parse("03036732577212944063491565474664")) == "84462026"
    )
