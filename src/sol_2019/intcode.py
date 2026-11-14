"""Resumable Intcode interpreter for 2019 puzzles."""

from collections import defaultdict, deque
from collections.abc import Iterable


def parse_program(text: str) -> list[int]:
    """Parse the comma-separated memory image of an Intcode program."""
    try:
        values = [int(value) for value in text.strip().split(",")]
    except ValueError as error:
        raise ValueError("expected comma-separated Intcode integers") from error
    if not values:
        raise ValueError("empty Intcode program")
    return values


class Computer:
    """Execute an Intcode program incrementally with sparse, expandable memory.

    The instruction pointer, relative base, and queued inputs persist between
    calls to `run`, allowing programs to pause for input or yield each output.
    """

    def __init__(self, program: Iterable[int], inputs: Iterable[int] = ()) -> None:
        """Load an independent memory image and queue the initial inputs."""
        self.memory: dict[int, int] = defaultdict(int, enumerate(program))
        self.inputs = deque(inputs)
        self.pc = 0
        self.relative_base = 0
        self.halted = False

    def read(self, address: int) -> int:
        """Read memory, treating unwritten nonnegative addresses as zero."""
        if address < 0:
            raise ValueError("negative memory address")
        return self.memory[address]

    def write(self, address: int, value: int) -> None:
        """Write memory, rejecting the negative addresses Intcode forbids."""
        if address < 0:
            raise ValueError("negative memory address")
        self.memory[address] = value

    def run(self) -> int | None:
        """Run until an output, a blocked input, or termination.

        Returns:
            The next output, or None when input is needed or the program halts.
            Check `halted` to distinguish those two cases.
        """
        while not self.halted:
            instruction = self.read(self.pc)
            op = instruction % 100

            def mode(offset: int, instruction: int = instruction) -> int:
                return instruction // (10 ** (offset + 1)) % 10

            def address(offset: int) -> int:
                value = self.read(self.pc + offset)
                kind = mode(offset)
                if kind == 0:
                    return value
                if kind == 2:
                    return self.relative_base + value
                raise ValueError("invalid write mode")

            def value(offset: int) -> int:
                kind = mode(offset)
                if kind == 1:
                    return self.read(self.pc + offset)
                return self.read(address(offset))

            if op == 99:
                self.halted = True
                return None
            if op in (1, 2, 7, 8):
                a, b = value(1), value(2)
                result = (
                    a + b
                    if op == 1
                    else a * b
                    if op == 2
                    else int(a < b)
                    if op == 7
                    else int(a == b)
                )
                self.write(address(3), result)
                self.pc += 4
            elif op == 3:
                if not self.inputs:
                    return None
                self.write(address(1), self.inputs.popleft())
                self.pc += 2
            elif op == 4:
                output = value(1)
                self.pc += 2
                return output
            elif op in (5, 6):
                condition = value(1)
                self.pc = value(2) if (condition != 0) == (op == 5) else self.pc + 3
            elif op == 9:
                self.relative_base += value(1)
                self.pc += 2
            else:
                raise ValueError(f"invalid opcode {op} at address {self.pc}")
        return None

    def finish(self) -> list[int]:
        """Collect all remaining output, requiring enough input to halt.

        Raises:
            ValueError: If execution blocks waiting for additional input.
        """
        outputs = []
        while not self.halted:
            output = self.run()
            if output is not None:
                outputs.append(output)
            elif not self.halted:
                raise ValueError("program needs more input")
        return outputs
