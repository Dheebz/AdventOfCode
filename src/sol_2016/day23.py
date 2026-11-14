"""2016 Day 23: Safe Cracking."""

from src.sol_2016.assembunny import Machine, Program, parse_program
from src.solution import Solution


class Puzzle(Solution[Program]):
    def parse(self, text: str) -> Program:
        return parse_program(text)

    def run(self, data: Program, initial: int) -> int:
        machine = Machine(data)
        machine.registers["a"] = initial
        return machine.run()["a"]

    def part1(self, data: Program) -> int:
        return self.run(data, 7)

    def part2(self, data: Program) -> int:
        return self.run(data, 12)


solution = Puzzle(year=2016, day=23, title="Safe Cracking")
