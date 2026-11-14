"""2018 Day 21: Chronal Conversion."""

from src.sol_2018.day19 import Data, parse_bound_program
from src.sol_2018.device import apply
from src.solution import Solution


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_bound_program(text)

    def halt_values(self, data: Data, *, first: bool) -> int:
        """Find the first or last distinct value that can trigger a device halt.

        Args:
            data: Instruction-pointer binding and parsed device program.
            first: Return the first halt value when true; otherwise find the
                last new value before the watched machine state repeats.

        Returns:
            The requested value to place in register zero.
        """
        bound, program = data
        comparisons = [
            (i, b if a == 0 else a, c)
            for i, (op, a, b, c) in enumerate(program)
            if op == "eqrr" and (a == 0) != (b == 0)
        ]
        if len(comparisons) != 1:
            raise ValueError("expected one comparison with register zero")
        watch, compared, destination = comparisons[0]
        if destination == bound:
            raise ValueError("comparison cannot write the instruction pointer")
        registers = [0] * 6
        pc = 0
        seen_states = set()
        seen_values = set()
        last_new = None
        # A verified division loop from this device instruction set.
        division = [
            ("seti", 0, None, 3),
            ("addi", 3, 1, 2),
            ("muli", 2, 256, 2),
            ("gtrr", 2, 4, 2),
            ("addr", 2, 1, 1),
            ("addi", 1, 1, 1),
            ("seti", 25, None, 1),
            ("addi", 3, 1, 3),
            ("seti", 17, None, 1),
            ("setr", 3, None, 4),
            ("seti", 7, None, 1),
        ]
        optimized = (
            bound == 1
            and len(program) >= 28
            and all(
                all(
                    want is None or got == want
                    for got, want in zip(instruction, pattern, strict=True)
                )
                for instruction, pattern in zip(program[17:28], division, strict=True)
            )
        )
        while 0 <= pc < len(program):
            registers[bound] = pc
            if pc == watch:
                value = registers[compared]
                if first:
                    return value
                # A repeated value alone is insufficient: other registers may
                # lead to a different future sequence. Detect full-state cycles.
                state = tuple(registers)
                if state in seen_states:
                    if last_new is None:
                        raise ValueError("no halt values")
                    return last_new
                seen_states.add(state)
                if value not in seen_values:
                    seen_values.add(value)
                    last_new = value
                # Force the non-halting branch to enumerate subsequent values.
                registers[destination] = 0
                pc = registers[bound] + 1
                continue
            if optimized and pc == 17 and registers[4] >= 0:
                registers[3] = registers[4] // 256
                registers[2] = 1
                registers[4] = registers[3]
                pc = 8
                continue
            op, a, b, c = program[pc]
            apply(op, registers, a, b, c)
            pc = registers[bound] + 1
        raise ValueError("device halted before a repeated halt value")

    def part1(self, data: Data) -> int:
        return self.halt_values(data, first=True)

    def part2(self, data: Data) -> int:
        return self.halt_values(data, first=False)


solution = Puzzle(year=2018, day=21, title="Chronal Conversion")
