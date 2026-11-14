"""Assembunny interpreter shared by the 2016 puzzles."""

from dataclasses import dataclass, field

type Instruction = tuple[str, ...]
type Program = list[Instruction]
REGISTERS = frozenset("abcd")
ARITIES = {"cpy": 2, "inc": 1, "dec": 1, "jnz": 2, "tgl": 1, "out": 1}


def parse_program(text: str) -> Program:
    """Parse instructions, rejecting unsupported opcodes and invalid operands."""
    program = []
    for number, line in enumerate(text.splitlines(), 1):
        instruction = tuple(line.split())
        if (
            not instruction
            or instruction[0] not in ARITIES
            or len(instruction) != ARITIES[instruction[0]] + 1
        ):
            raise ValueError(f"line {number}: invalid instruction")
        for operand in instruction[1:]:
            if operand not in REGISTERS:
                try:
                    int(operand)
                except ValueError as error:
                    raise ValueError(f"line {number}: invalid operand") from error
        program.append(instruction)
    return program


@dataclass
class Machine:
    """Run a mutable Assembunny program with isolated registers and code."""

    program: Program
    registers: dict[str, int] = field(
        default_factory=lambda: dict.fromkeys(REGISTERS, 0)
    )
    pc: int = 0

    def __post_init__(self) -> None:
        """Give each machine its own mutable instruction list."""
        # `tgl` rewrites instructions, so machines must not share a program list.
        self.program = self.program.copy()

    def value(self, operand: str) -> int:
        """Resolve an operand as either a register value or an integer literal."""
        return self.registers[operand] if operand in REGISTERS else int(operand)

    def step(self) -> int | None:
        """Execute one instruction and return its output, if it emits one.

        Toggled instructions with invalid destinations are no-ops, as required by
        Assembunny; the caller must ensure the program counter is in range.
        """
        op, *args = self.program[self.pc]
        advance = 1
        output = None
        if op == "cpy" and args[1] in REGISTERS:
            self.registers[args[1]] = self.value(args[0])
        elif op == "inc" and args[0] in REGISTERS:
            self.registers[args[0]] += 1
        elif op == "dec" and args[0] in REGISTERS:
            self.registers[args[0]] -= 1
        elif op == "jnz" and self.value(args[0]) != 0:
            advance = self.value(args[1])
        elif op == "tgl":
            target = self.pc + self.value(args[0])
            if 0 <= target < len(self.program):
                old = self.program[target]
                replacement = (
                    ("dec" if old[0] == "inc" else "inc")
                    if len(old) == 2
                    else ("cpy" if old[0] == "jnz" else "jnz")
                )
                self.program[target] = (replacement, *old[1:])
        elif op == "out":
            output = self.value(args[0])
        self.pc += advance
        return output

    def optimize(self) -> bool:
        """Collapse recognized terminating addition or multiplication loops.

        Distinct-register and positive-counter checks preserve the behavior of
        the original loops, including cases that would otherwise not terminate.
        """
        block6 = self.program[self.pc : self.pc + 6]
        if len(block6) == 6:
            copy, inc, dec, jump, outer_dec, outer_jump = block6
            if (
                len(copy) == 3
                and copy[0] == "cpy"
                and len(inc) == 2
                and inc[0] == "inc"
                and len(dec) == 2
                and dec[0] == "dec"
                and len(outer_dec) == 2
                and outer_dec[0] == "dec"
                and jump == ("jnz", dec[1], "-2")
                and outer_jump == ("jnz", outer_dec[1], "-5")
                and copy[2] == dec[1]
                and {inc[1], dec[1], outer_dec[1]} <= REGISTERS
                and len({inc[1], dec[1], outer_dec[1]}) == 3
                and copy[1] not in {inc[1], dec[1], outer_dec[1]}
                and self.value(copy[1]) > 0
                and self.registers[outer_dec[1]] > 0
            ):
                self.registers[inc[1]] += (
                    self.value(copy[1]) * self.registers[outer_dec[1]]
                )
                self.registers[dec[1]] = self.registers[outer_dec[1]] = 0
                self.pc += 6
                return True
        block = self.program[self.pc : self.pc + 3]
        if len(block) != 3 or len(block[0]) != 2 or len(block[1]) != 2:
            return False
        first, second, jump = block
        if first[0] != "inc" or second[0] != "dec" or jump != ("jnz", second[1], "-2"):
            return False
        dest, counter = first[1], second[1]
        if (
            dest not in REGISTERS
            or counter not in REGISTERS
            or dest == counter
            or self.registers[counter] <= 0
        ):
            return False
        self.registers[dest] += self.registers[counter]
        self.registers[counter] = 0
        self.pc += 3
        return True

    def run(self) -> dict[str, int]:
        """Execute until the program counter leaves the program and return registers."""
        while 0 <= self.pc < len(self.program):
            if not self.optimize():
                self.step()
        return self.registers.copy()
