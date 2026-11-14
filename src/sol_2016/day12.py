"""2016 Day 12: Leonardo's Monorail."""

from src.sol_2016.assembunny import Machine, Program, parse_program
from src.solution import Solution


class Puzzle(Solution[Program]):
    def parse(self, text: str) -> Program:
        return parse_program(text)

    def part1(self, data: Program) -> int:
        return Machine(data).run()["a"]

    def part2(self, data: Program) -> int:
        machine = Machine(data)
        machine.registers["c"] = 1
        return machine.run()["a"]


solution = Puzzle(year=2016, day=12, title="Leonardo's Monorail")
