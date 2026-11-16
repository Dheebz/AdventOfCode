"""Advent of Code 2024 Day 17: Chronospatial Computer."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> tuple[int, int, int, list[int]]:
    """Parse the registers and program from the debugger dump.

    Args:
        raw: Input text with register initializations followed by the program.

    Returns:
        Tuple of initial A, B, C values and the list of program opcodes.
    """
    parts = raw.strip().splitlines()
    a = int(parts[0].split(":")[1].strip())
    b = int(parts[1].split(":")[1].strip())
    c = int(parts[2].split(":")[1].strip())
    program = [int(x) for x in parts[4].split(":")[1].strip().split(",")]
    return a, b, c, program


def run_program(a: int, b: int, c: int, program: list[int]) -> list[int]:
    """Execute the chronospatial computer program with the given registers.

    Args:
        a: Initial value for register A.
        b: Initial value for register B.
        c: Initial value for register C.
        program: List of opcode-instruction pairs.

    Returns:
        List of output values emitted by the `out` instruction.
    """
    ip = 0
    output: list[int] = []

    def combo(value: int) -> int:
        if value <= 3:
            return value
        if value == 4:
            return a
        if value == 5:
            return b
        if value == 6:
            return c
        raise ValueError("Invalid combo operand")

    if len(program) % 2:
        raise ValueError("Program must have an even number of integers")

    while 0 <= ip + 1 < len(program):
        opcode = program[ip]
        operand = program[ip + 1]
        if opcode == 0:  # adv
            a //= 2 ** combo(operand)
        elif opcode == 1:  # bxl
            b ^= operand
        elif opcode == 2:  # bst
            b = combo(operand) % 8
        elif opcode == 3:  # jnz
            if a != 0:
                ip = operand
                continue
        elif opcode == 4:  # bxc
            b ^= c
        elif opcode == 5:  # out
            output.append(combo(operand) % 8)
        elif opcode == 6:  # bdv
            b = a // (2 ** combo(operand))
        elif opcode == 7:  # cdv
            c = a // (2 ** combo(operand))
        else:
            raise ValueError(f"Unknown opcode {opcode}")
        ip += 2
    return output


def solve_part_one(data: tuple[int, int, int, list[int]]) -> str:
    """Determine the output string produced by the debugger program.

    Args:
        data: Initial values for registers A, B, C and the program.

    Returns:
        Comma-separated string of all outputs.
    """
    a, b, c, program = data
    output = run_program(a, b, c, program)
    return ",".join(str(value) for value in output)


def solve_part_two(data: tuple[int, int, int, list[int]]) -> int:
    """Find the lowest positive initial `A` that causes the program to output itself.

    The puzzle program consumes A in three-bit chunks. Build candidates from
    the end of its output, retaining only those matching the target suffix;
    arbitrary programs need not admit this backwards search.

    Args:
        data: Initial registers (A ignored) and the program list.

    Returns:
        Minimum positive `A` that makes the output equal the program.
    """
    _, b, c, program = data
    target = program
    candidates = [0]
    for idx in range(len(target) - 1, -1, -1):
        new_candidates: list[int] = []
        suffix_len = len(target) - idx
        for cand in candidates:
            for digit in range(8):
                a_val = (cand << 3) | digit
                out = run_program(a_val, b, c, program)
                if out[-suffix_len:] == target[idx:]:
                    new_candidates.append(a_val)
        candidates = new_candidates
    return min(candidates)


class Puzzle(Solution[tuple[int, int, int, list[int]]]):
    def parse(self, text: str) -> tuple[int, int, int, list[int]]:
        return parse_input(text)

    def part1(self, data: tuple[int, int, int, list[int]]) -> str:
        return solve_part_one(data)

    def part2(self, data: tuple[int, int, int, list[int]]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=17, title="Chronospatial Computer")
