"""2020 Day 14: Docking Data."""

import re

from src.solution import Solution

type Instruction = tuple[str, int, str | int]


class Puzzle(Solution[list[Instruction]]):
    def parse(self, text: str) -> list[Instruction]:
        instructions = []
        for number, line in enumerate(text.splitlines(), 1):
            if match := re.fullmatch(r"mask = ([X01]{36})", line):
                instructions.append(("mask", 0, match[1]))
            elif match := re.fullmatch(r"mem\[(\d+)\] = (\d+)", line):
                instructions.append(("mem", int(match[1]), int(match[2])))
            else:
                raise ValueError(f"line {number}: invalid docking instruction")
        return instructions

    def part1(self, data: list[Instruction]) -> int:
        memory = {}
        mask = None
        for op, address, value in data:
            if op == "mask":
                assert isinstance(value, str)
                mask = value
            else:
                if mask is None or not isinstance(value, int):
                    raise ValueError("memory write before mask")
                memory[address] = (value & int(mask.replace("X", "1"), 2)) | int(
                    mask.replace("X", "0"), 2
                )
        return sum(memory.values())

    def part2(self, data: list[Instruction]) -> int:
        memory = {}
        mask = None
        for op, address, value in data:
            if op == "mask":
                assert isinstance(value, str)
                mask = value
            else:
                if mask is None or not isinstance(value, int):
                    raise ValueError("memory write before mask")
                base = address | int(mask.replace("X", "0"), 2)
                floating = [35 - i for i, char in enumerate(mask) if char == "X"]
                addresses = [base & ~(sum(1 << bit for bit in floating))]
                for bit in floating:
                    addresses += [address | (1 << bit) for address in addresses]
                for target in addresses:
                    memory[target] = value
        return sum(memory.values())


solution = Puzzle(year=2020, day=14, title="Docking Data")
