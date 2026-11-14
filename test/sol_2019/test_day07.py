from src.sol_2019.day07 import solution


def test_part1() -> None:
    program = solution.parse("3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0")
    assert solution.part1(program) == 43210


def test_part2() -> None:
    program = solution.parse(
        "3,26,1001,26,-4,26,3,27,1002,27,2,27,1,27,26,27,4,27,1001,28,-1,28,1005,28,6,99,0,0,5"
    )
    assert solution.part2(program) == 139629729
