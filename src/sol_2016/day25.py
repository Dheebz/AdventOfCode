"""2016 Day 25: Clock Signal."""

from itertools import count

from src.sol_2016.assembunny import Machine, Program, parse_program
from src.solution import Solution


class Puzzle(Solution[Program]):
    def parse(self, text: str) -> Program:
        return parse_program(text)

    def is_clock(self, data: Program, initial: int) -> bool:
        """Prove a candidate emits an infinite alternating clock signal.

        Repeating the complete machine state and expected bit after producing
        output proves a productive cycle; a silent loop is not a clock signal.
        """
        machine = Machine(data)
        machine.registers["a"] = initial
        expected = 0
        seen: dict[tuple[object, ...], int] = {}
        outputs = 0
        while 0 <= machine.pc < len(machine.program):
            state = (
                machine.pc,
                tuple(sorted(machine.registers.items())),
                tuple(machine.program),
                expected,
            )
            if state in seen:
                return outputs > seen[state]
            seen[state] = outputs
            if machine.optimize():
                continue
            value = machine.step()
            if value is not None:
                if value != expected:
                    return False
                outputs += 1
                expected ^= 1
        return False

    def part1(self, data: Program) -> int:
        return next(initial for initial in count() if self.is_clock(data, initial))

    def part2(self, data: Program) -> None:
        return None


solution = Puzzle(year=2016, day=25, title="Clock Signal")
