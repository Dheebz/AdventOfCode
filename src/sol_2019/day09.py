"""2019 Day 9: Sensor Boost."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def boost(self, data: list[int], mode: int) -> int:
        outputs = Computer(data, [mode]).finish()
        if len(outputs) != 1:
            raise ValueError("expected exactly one BOOST output")
        return outputs[0]

    def part1(self, data: list[int]) -> int:
        return self.boost(data, 1)

    def part2(self, data: list[int]) -> int:
        return self.boost(data, 2)


solution = Puzzle(year=2019, day=9, title="Sensor Boost")
