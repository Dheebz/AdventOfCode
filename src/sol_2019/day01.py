"""2019 Day 1: The Tyranny of the Rocket Equation."""

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            masses = [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected integer module masses") from error
        if any(mass < 0 for mass in masses):
            raise ValueError("module masses must be nonnegative")
        return masses

    def part1(self, data: list[int]) -> int:
        return sum(max(0, mass // 3 - 2) for mass in data)

    def part2(self, data: list[int]) -> int:
        total = 0
        for mass in data:
            fuel = mass // 3 - 2
            while fuel > 0:
                total += fuel
                fuel = fuel // 3 - 2
        return total


solution = Puzzle(year=2019, day=1, title="The Tyranny of the Rocket Equation")
