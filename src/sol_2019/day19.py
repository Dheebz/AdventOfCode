"""2019 Day 19: Tractor Beam."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def beam(self, data: list[int], x: int, y: int) -> int:
        if x < 0 or y < 0:
            return 0
        result = Computer(data, [x, y]).finish()
        if len(result) != 1 or result[0] not in (0, 1):
            raise ValueError("invalid tractor beam response")
        return result[0]

    def part1(self, data: list[int]) -> int:
        return sum(self.beam(data, x, y) for y in range(50) for x in range(50))

    def square(self, data: list[int], size: int) -> tuple[int, int]:
        """Find the first square using the puzzle beam's monotonic boundaries.

        This follows the left edge as rows increase and checks the opposite
        corner. It assumes each beam row is contiguous and the beam's edges
        move monotonically, rather than verifying every cell of the square.

        Raises:
            ValueError: If the requested square size is not positive.
        """
        if size < 1:
            raise ValueError("square size must be positive")
        x, y = 0, size - 1
        while True:
            while not self.beam(data, x, y):
                x += 1
            if self.beam(data, x + size - 1, y - size + 1):
                return x, y - size + 1
            y += 1

    def part2(self, data: list[int]) -> int:
        x, y = self.square(data, 100)
        return x * 10000 + y


solution = Puzzle(year=2019, day=19, title="Tractor Beam")
