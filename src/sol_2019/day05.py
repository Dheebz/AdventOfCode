"""2019 Day 5: Sunny with a Chance of Asteroids."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def diagnostic(self, data: list[int], system: int) -> int:
        outputs = Computer(data, [system]).finish()
        if not outputs or any(value != 0 for value in outputs[:-1]):
            raise ValueError("diagnostic failed or produced no result")
        return outputs[-1]

    def part1(self, data: list[int]) -> int:
        return self.diagnostic(data, 1)

    def part2(self, data: list[int]) -> int:
        return self.diagnostic(data, 5)


solution = Puzzle(year=2019, day=5, title="Sunny with a Chance of Asteroids")
