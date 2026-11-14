from src.sol_2019.day02 import solution
from src.sol_2019.intcode import Computer


def test_part1() -> None:
    assert solution.execute(solution.parse("1,0,0,0,99"), 0, 0) == 2
    computer = Computer([2, 3, 0, 3, 99])
    computer.finish()
    assert computer.read(3) == 6


def test_part2() -> None:
    program = [1, 0, 0, 0, 99] + [0] * 95
    program[10] = 19690720
    assert solution.part2(program) == 310


def test_relative_mode_and_pause() -> None:
    program = [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99]
    assert Computer(program).finish() == program
    computer = Computer([3, 0, 4, 0, 99])
    assert computer.run() is None and not computer.halted
    computer.inputs.append(42)
    assert computer.run() == 42
    assert computer.finish() == []
