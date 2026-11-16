"""2019 Day 21: Springdroid Adventure."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution

# Jump if any of A/B/C is a hole and landing tile D is ground. In RUN mode,
# also require ground at E or H so the droid can continue after landing.
WALK = ("NOT A J", "NOT B T", "OR T J", "NOT C T", "OR T J", "AND D J", "WALK")
RUN = (
    "NOT A J",
    "NOT B T",
    "OR T J",
    "NOT C T",
    "OR T J",
    "AND D J",
    "NOT E T",
    "NOT T T",
    "OR H T",
    "AND T J",
    "RUN",
)


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def run_script(self, data: list[int], script: tuple[str, ...]) -> int:
        text = "\n".join(script) + "\n"
        outputs = Computer(data, map(ord, text)).finish()
        if not outputs or outputs[-1] <= 255:
            raise ValueError("springdroid did not reach the hull")
        return outputs[-1]

    def part1(self, data: list[int]) -> int:
        return self.run_script(data, WALK)

    def part2(self, data: list[int]) -> int:
        return self.run_script(data, RUN)


solution = Puzzle(year=2019, day=21, title="Springdroid Adventure")
