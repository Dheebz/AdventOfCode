"""2018 Day 25: Four-Dimensional Adventure."""

from src.solution import Solution

type Point = tuple[int, int, int, int]


class Puzzle(Solution[list[Point]]):
    def parse(self, text: str) -> list[Point]:
        points = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                values = tuple(map(int, line.split(",")))
                if len(values) != 4:
                    raise ValueError
            except ValueError as error:
                raise ValueError(f"line {number}: expected four coordinates") from error
            points.append((values[0], values[1], values[2], values[3]))
        return points

    def part1(self, data: list[Point]) -> int:
        remaining = set(range(len(data)))
        constellations = 0
        while remaining:
            pending = [remaining.pop()]
            constellations += 1
            while pending:
                point = data[pending.pop()]
                neighbors = {
                    i
                    for i in remaining
                    if sum(abs(a - b) for a, b in zip(point, data[i], strict=True)) <= 3
                }
                remaining -= neighbors
                pending.extend(neighbors)
        return constellations

    def part2(self, data: list[Point]) -> None:
        return None


solution = Puzzle(year=2018, day=25, title="Four-Dimensional Adventure")
