"""2019 Day 2: 1202 Program Alarm."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def execute(self, data: list[int], noun: int, verb: int) -> int:
        computer = Computer(data)
        computer.write(1, noun)
        computer.write(2, verb)
        computer.finish()
        return computer.read(0)

    def part1(self, data: list[int]) -> int:
        return self.execute(data, 12, 2)

    def part2(self, data: list[int]) -> int:
        for noun in range(100):
            for verb in range(100):
                if self.execute(data, noun, verb) == 19690720:
                    return 100 * noun + verb
        raise ValueError("no noun and verb produce the target")


solution = Puzzle(year=2019, day=2, title="1202 Program Alarm")
