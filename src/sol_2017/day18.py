"""2017 Day 18: Duet."""

from collections import defaultdict, deque
from dataclasses import dataclass, field

from src.solution import Solution

type Instruction = tuple[str, ...]
type Data = list[Instruction]
ARITY = {"snd": 1, "set": 2, "add": 2, "mul": 2, "mod": 2, "rcv": 1, "jgz": 2}


@dataclass
class Machine:
    """A Duet interpreter with its own registers, inbox and send count."""

    program: Data
    registers: dict[str, int] = field(default_factory=lambda: defaultdict(int))
    inbox: deque[int] = field(default_factory=deque)
    pc: int = 0
    sends: int = 0

    def value(self, token: str) -> int:
        return self.registers[token] if token.isalpha() else int(token)

    def step(
        self, *, concurrent: bool, last_sound: int | None = None
    ) -> tuple[bool, int | None]:
        """Execute one instruction, or report a blocked or terminated machine.

        Returns:
            A progress flag and an emitted or recovered value, if any. In
            concurrent mode an empty receive leaves the instruction pending.
        """
        if not 0 <= self.pc < len(self.program):
            return False, None
        op, *args = self.program[self.pc]
        x = args[0]
        if op == "rcv" and concurrent:
            if not self.inbox:
                return False, None
            self.registers[x] = self.inbox.popleft()
        elif op == "rcv":
            if self.value(x) != 0:
                return False, last_sound
        elif op == "snd":
            self.pc += 1
            self.sends += 1
            return True, self.value(x)
        elif op == "jgz":
            if self.value(x) > 0:
                self.pc += self.value(args[1])
                return True, None
        else:
            y = self.value(args[1])
            if op == "set":
                self.registers[x] = y
            elif op == "add":
                self.registers[x] += y
            elif op == "mul":
                self.registers[x] *= y
            elif op == "mod":
                self.registers[x] %= y
        self.pc += 1
        return True, None


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        program = []
        for number, line in enumerate(text.splitlines(), 1):
            parts = tuple(line.split())
            if not parts or parts[0] not in ARITY or len(parts) != ARITY[parts[0]] + 1:
                raise ValueError(f"line {number}: invalid instruction")
            for operand in parts[1:]:
                if not (operand.isascii() and operand.isalpha() and operand.islower()):
                    try:
                        int(operand)
                    except ValueError as error:
                        raise ValueError(f"line {number}: invalid operand") from error
            if (
                parts[0] in {"set", "add", "mul", "mod", "rcv"}
                and not parts[1].isalpha()
            ):
                raise ValueError(f"line {number}: destination must be a register")
            program.append(parts)
        return program

    def part1(self, data: Data) -> int:
        machine = Machine(data)
        sound = None
        while True:
            running, output = machine.step(concurrent=False, last_sound=sound)
            if not running:
                if output is None:
                    raise ValueError("program ended without recovering a sound")
                return output
            if output is not None:
                sound = output

    def part2(self, data: Data) -> int:
        machines = [Machine(data), Machine(data)]
        machines[1].registers["p"] = 1
        while True:
            progress = False
            for i, machine in enumerate(machines):
                running, output = machine.step(concurrent=True)
                progress |= running
                if output is not None:
                    machines[1 - i].inbox.append(output)
            # Each machine gets a turn before declaring deadlock; a send in
            # either turn may unblock the other on the next pass.
            if not progress:
                return machines[1].sends


solution = Puzzle(year=2017, day=18, title="Duet")
