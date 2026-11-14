"""2017 Day 23: Coprocessor Conflagration."""

from collections import defaultdict
from math import isqrt

from src.solution import Solution

type Instruction = tuple[str, str, str]
type Data = list[Instruction]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        program = []
        for number, line in enumerate(text.splitlines(), 1):
            parts = line.split()
            if len(parts) != 3 or parts[0] not in {"set", "sub", "mul", "jnz"}:
                raise ValueError(f"line {number}: invalid instruction")
            op, x, y = parts
            for operand in (x, y):
                if not (operand.isascii() and operand.isalpha() and operand.islower()):
                    try:
                        int(operand)
                    except ValueError as error:
                        raise ValueError(f"line {number}: invalid operand") from error
            if op != "jnz" and not x.isalpha():
                raise ValueError(f"line {number}: expected a register")
            program.append((op, x, y))
        return program

    def execute(self, data: Data, initial: int = 0) -> tuple[dict[str, int], int]:
        registers: dict[str, int] = defaultdict(int)
        registers["a"] = initial
        pc = multiplications = 0

        def value(token: str) -> int:
            return registers[token] if token.isalpha() else int(token)

        while 0 <= pc < len(data):
            op, x, y = data[pc]
            if op == "jnz":
                pc += value(y) if value(x) else 1
                continue
            if op == "set":
                registers[x] = value(y)
            elif op == "sub":
                registers[x] -= value(y)
            else:
                registers[x] *= value(y)
                multiplications += 1
            pc += 1
        return registers, multiplications

    def part1(self, data: Data) -> int:
        return self.execute(data)[1]

    def part2(self, data: Data) -> int:
        # The input's nested multiplication loops test each number in an
        # arithmetic progression for compositeness. Verify their full shape
        # before replacing those loops with equivalent trial division.
        template = [
            "set b *",
            "set c b",
            "jnz a 2",
            "jnz 1 5",
            "mul b *",
            "sub b *",
            "set c b",
            "sub c *",
            "set f 1",
            "set d 2",
            "set e 2",
            "set g d",
            "mul g e",
            "sub g b",
            "jnz g 2",
            "set f 0",
            "sub e -1",
            "set g e",
            "sub g b",
            "jnz g -8",
            "sub d -1",
            "set g d",
            "sub g b",
            "jnz g -13",
            "jnz f 2",
            "sub h -1",
            "set g b",
            "sub g c",
            "jnz g 2",
            "jnz 1 3",
            "sub b *",
            "jnz 1 -23",
        ]
        if len(data) == len(template) and all(
            all(
                expected == "*" or actual == expected
                for actual, expected in zip(instruction, pattern.split(), strict=True)
            )
            for instruction, pattern in zip(data, template, strict=True)
        ):
            try:
                start = int(data[0][2]) * int(data[4][2]) - int(data[5][2])
                end = start - int(data[7][2])
                step = -int(data[30][2])
            except ValueError as error:
                raise ValueError("expected numeric progression constants") from error
            if step <= 0 or end < start or (end - start) % step or start < 3:
                raise ValueError("invalid coprocessor progression")
            return sum(
                any(number % divisor == 0 for divisor in range(2, isqrt(number) + 1))
                for number in range(start, end + 1, step)
            )
        return self.execute(data, initial=1)[0].get("h", 0)


solution = Puzzle(year=2017, day=23, title="Coprocessor Conflagration")
