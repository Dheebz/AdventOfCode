"""2017 Day 8: I Heard You Like Registers."""

import operator
import re
from collections import defaultdict

from src.solution import Solution

type Instruction = tuple[str, str, int, str, str, int]
OPS = {
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
    "==": operator.eq,
    "!=": operator.ne,
}
LINE = re.compile(r"([a-z]+) (inc|dec) (-?\d+) if ([a-z]+) (<=|>=|==|!=|<|>) (-?\d+)")


class Puzzle(Solution[list[Instruction]]):
    def parse(self, text: str) -> list[Instruction]:
        instructions = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid register instruction")
            target, action, amount, condition, op, value = match.groups()
            instructions.append(
                (target, action, int(amount), condition, op, int(value))
            )
        return instructions

    def run(self, data: list[Instruction]) -> tuple[int, int]:
        registers: dict[str, int] = defaultdict(int)
        highest = 0
        for target, action, amount, condition, op, value in data:
            if OPS[op](registers[condition], value):
                registers[target] += amount * (1 if action == "inc" else -1)
                highest = max(highest, registers[target])
        return max(registers.values(), default=0), highest

    def part1(self, data: list[Instruction]) -> int:
        return self.run(data)[0]

    def part2(self, data: list[Instruction]) -> int:
        return self.run(data)[1]


solution = Puzzle(year=2017, day=8, title="I Heard You Like Registers")
