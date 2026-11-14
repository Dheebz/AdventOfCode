"""2018 Day 19: Go With The Flow."""

from math import isqrt

from src.sol_2018.device import OPS, apply
from src.solution import Solution

type Instruction = tuple[str, int, int, int]
type Data = tuple[int, list[Instruction]]


def parse_bound_program(text: str) -> Data:
    """Parse device instructions and the register bound to the instruction pointer."""
    lines = text.splitlines()
    if not lines or not lines[0].startswith("#ip "):
        raise ValueError("expected instruction pointer binding")
    try:
        bound = int(lines[0].split()[1])
        if not 0 <= bound < 6:
            raise ValueError
    except (ValueError, IndexError) as error:
        raise ValueError("invalid instruction pointer binding") from error
    program = []
    for number, line in enumerate(lines[1:], 2):
        parts = line.split()
        try:
            if len(parts) != 4 or parts[0] not in OPS:
                raise ValueError
            a, b, c = map(int, parts[1:])
            program.append((parts[0], a, b, c))
        except ValueError as error:
            raise ValueError(f"line {number}: invalid device instruction") from error
    return bound, program


def run(data: Data, initial: int = 0) -> list[int]:
    """Run the bound-pointer device to completion and return its registers.

    Args:
        data: Bound register and instructions to execute.
        initial: Initial value of register zero; all other registers start at zero.

    Returns:
        Final register values after the instruction pointer leaves the program.
    """
    bound, program = data
    registers = [initial, 0, 0, 0, 0, 0]
    pc = 0
    while 0 <= pc < len(program):
        registers[bound] = pc
        op, a, b, c = program[pc]
        apply(op, registers, a, b, c)
        pc = registers[bound] + 1
    return registers


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_bound_program(text)

    def part1(self, data: Data) -> int:
        return run(data)[0]

    def part2(self, data: Data) -> int:
        bound, program = data
        # The 15-instruction loop enumerates factor pairs and adds divisors.
        # Only substitute the divisor sum when every relevant instruction matches.
        expected = [
            ("seti", 1, None, 5),
            ("seti", 1, None, 4),
            ("mulr", 5, 4, 2),
            ("eqrr", 2, 1, 2),
            ("addr", 2, 3, 3),
            ("addi", 3, 1, 3),
            ("addr", 5, 0, 0),
            ("addi", 4, 1, 4),
            ("gtrr", 4, 1, 2),
            ("addr", 3, 2, 3),
            ("seti", 2, None, 3),
            ("addi", 5, 1, 5),
            ("gtrr", 5, 1, 2),
            ("addr", 2, 3, 3),
            ("seti", 1, None, 3),
        ]
        if (
            bound == 3
            and len(program) > 16
            and all(
                all(
                    want is None or got == want
                    for got, want in zip(instruction, pattern, strict=True)
                )
                for instruction, pattern in zip(program[1:16], expected, strict=True)
            )
        ):
            registers = [1, 0, 0, 0, 0, 0]
            pc = 0
            visited = set()
            while 0 <= pc < len(program) and pc != 1:
                state = (pc, *registers)
                if state in visited:
                    raise ValueError("initialization does not reach factor loop")
                visited.add(state)
                registers[bound] = pc
                op, a, b, c = program[pc]
                apply(op, registers, a, b, c)
                pc = registers[bound] + 1
            if pc != 1 or registers[1] < 1 or registers[0] != 0:
                raise ValueError("unsupported factor-loop initialization")
            number = registers[1]
            return sum(
                divisor + (number // divisor if divisor * divisor != number else 0)
                for divisor in range(1, isqrt(number) + 1)
                if number % divisor == 0
            )
        return run(data, initial=1)[0]


solution = Puzzle(year=2018, day=19, title="Go With The Flow")
