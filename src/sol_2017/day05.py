"""2017 Day 5: A Maze of Twisty Trampolines, All Alike."""

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            return [int(line) for line in text.splitlines()]
        except ValueError as error:
            raise ValueError("expected one integer offset per line") from error

    def steps(self, data: list[int], *, strange: bool) -> int:
        offsets = data.copy()
        index = steps = 0
        while 0 <= index < len(offsets):
            jump = offsets[index]
            offsets[index] += -1 if strange and jump >= 3 else 1
            index += jump
            steps += 1
        return steps

    def part1(self, data: list[int]) -> int:
        return self.steps(data, strange=False)

    def part2(self, data: list[int]) -> int:
        return self.steps(data, strange=True)


solution = Puzzle(year=2017, day=5, title="A Maze of Twisty Trampolines, All Alike")
