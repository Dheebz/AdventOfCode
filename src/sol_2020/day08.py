"""2020 Day 8: Handheld Halting."""

from src.solution import Solution

type Data = list[tuple[str, int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        program = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                op, value = line.split()
                if op not in {"acc", "jmp", "nop"}:
                    raise ValueError
                program.append((op, int(value)))
            except ValueError as error:
                raise ValueError(f"line {number}: invalid instruction") from error
        return program

    def run(self, data: Data, flip: int | None = None) -> tuple[bool, int]:
        """Execute until termination or a repeated instruction.

        Args:
            data: Handheld instructions as operation and argument pairs.
            flip: Optional instruction index whose jump/no-op is swapped.

        Returns:
            Whether execution terminated normally and the final accumulator.

        Raises:
            ValueError: If execution jumps outside the valid program range.
        """
        pc = accumulator = 0
        seen = set()
        while pc not in seen:
            if pc == len(data):
                return True, accumulator
            if not 0 <= pc < len(data):
                raise ValueError("instruction pointer outside program")
            seen.add(pc)
            op, argument = data[pc]
            if pc == flip:
                op = {"jmp": "nop", "nop": "jmp"}.get(op, op)
            if op == "acc":
                accumulator += argument
            pc += argument if op == "jmp" else 1
        return False, accumulator

    def part1(self, data: Data) -> int:
        return self.run(data)[1]

    def part2(self, data: Data) -> int:
        for index, (op, _) in enumerate(data):
            if op in {"jmp", "nop"}:
                try:
                    terminated, accumulator = self.run(data, index)
                except ValueError:
                    continue
                if terminated:
                    return accumulator
        raise ValueError("no single change repairs the program")


solution = Puzzle(year=2020, day=8, title="Handheld Halting")
