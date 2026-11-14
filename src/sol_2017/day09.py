"""2017 Day 9: Stream Processing."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        stream = text.strip()
        if not stream:
            raise ValueError("expected a stream")
        return stream

    def process(self, data: str) -> tuple[int, int]:
        depth = score = garbage_count = 0
        garbage = cancelled = False
        for char in data:
            if cancelled:
                cancelled = False
            elif garbage and char == "!":
                cancelled = True
            elif garbage and char == ">":
                garbage = False
            elif garbage:
                garbage_count += 1
            elif char == "<":
                garbage = True
            elif char == "{":
                depth += 1
                score += depth
            elif char == "}":
                depth -= 1
                if depth < 0:
                    raise ValueError("unbalanced group")
            elif char != ",":
                raise ValueError("invalid stream character")
        if depth or garbage or cancelled:
            raise ValueError("incomplete stream")
        return score, garbage_count

    def part1(self, data: str) -> int:
        return self.process(data)[0]

    def part2(self, data: str) -> int:
        return self.process(data)[1]


solution = Puzzle(year=2017, day=9, title="Stream Processing")
