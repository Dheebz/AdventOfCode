"""2018 Day 16: Chronal Classification."""

import re

from src.sol_2018.device import OPS, apply
from src.solution import Solution

type Instruction = tuple[int, int, int, int]
type Sample = tuple[list[int], Instruction, list[int]]
type Data = tuple[list[Sample], list[Instruction]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        samples = []
        program = []
        index = 0

        def numbers(line: str) -> list[int]:
            return [int(value) for value in re.findall(r"-?\d+", line)]

        while index < len(lines):
            line = lines[index]
            if not line:
                index += 1
                continue
            if line.startswith("Before:"):
                if index + 2 >= len(lines) or not lines[index + 2].startswith("After:"):
                    raise ValueError("incomplete sample")
                before, instruction, after = (
                    numbers(line),
                    numbers(lines[index + 1]),
                    numbers(lines[index + 2]),
                )
                if any(len(values) != 4 for values in (before, instruction, after)):
                    raise ValueError("invalid sample")
                samples.append(
                    (
                        before,
                        (
                            instruction[0],
                            instruction[1],
                            instruction[2],
                            instruction[3],
                        ),
                        after,
                    )
                )
                index += 3
            else:
                try:
                    instruction = list(map(int, line.split()))
                    if len(instruction) != 4:
                        raise ValueError
                except ValueError as error:
                    raise ValueError("invalid program instruction") from error
                program.append(
                    (instruction[0], instruction[1], instruction[2], instruction[3])
                )
                index += 1
        return samples, program

    def matches(self, sample: Sample) -> set[str]:
        before, (_, a, b, c), after = sample
        result = set()
        for op in OPS:
            registers = before.copy()
            try:
                apply(op, registers, a, b, c)
            except ValueError:
                continue
            if registers == after:
                result.add(op)
        return result

    def part1(self, data: Data) -> int:
        return sum(len(self.matches(sample)) >= 3 for sample in data[0])

    def part2(self, data: Data) -> int:
        """Execute the program after resolving opcode candidates by elimination.

        Raises:
            ValueError: If the samples do not resolve to an unambiguous mapping
                through singleton elimination, or if resolved mappings conflict.
        """
        samples, program = data
        possibilities = {opcode: set(OPS) for opcode, _, _, _ in program}
        for sample in samples:
            opcode = sample[1][0]
            possibilities.setdefault(opcode, set(OPS)).intersection_update(
                self.matches(sample)
            )
        resolved: dict[int, str] = {}
        while len(resolved) < len(possibilities):
            singles = [
                (opcode, next(iter(options)))
                for opcode, options in possibilities.items()
                if opcode not in resolved and len(options) == 1
            ]
            if not singles:
                raise ValueError("opcode mapping is ambiguous or inconsistent")
            for opcode, name in singles:
                if name in resolved.values():
                    raise ValueError("conflicting opcode mapping")
                resolved[opcode] = name
                for other, options in possibilities.items():
                    if other != opcode:
                        options.discard(name)
        registers = [0] * 4
        for opcode, a, b, c in program:
            apply(resolved[opcode], registers, a, b, c)
        return registers[0]


solution = Puzzle(year=2018, day=16, title="Chronal Classification")
