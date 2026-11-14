"""2015 Day 14: Reindeer Olympics."""

import re

from src.solution import Solution

type Data = list[tuple[int, int, int]]
PATTERN = re.compile(
    r"\w+ can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\."
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        racers = []
        for number, line in enumerate(text.splitlines(), 1):
            match = PATTERN.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid reindeer")
            speed, fly, rest = map(int, match.groups())
            if fly + rest == 0:
                raise ValueError(f"line {number}: empty cycle")
            racers.append((speed, fly, rest))
        if not racers:
            raise ValueError("no reindeer")
        return racers

    def distance(self, racer: tuple[int, int, int], seconds: int) -> int:
        speed, fly, rest = racer
        cycles, remainder = divmod(seconds, fly + rest)
        return speed * (cycles * fly + min(fly, remainder))

    def winning_distance(self, data: Data, seconds: int) -> int:
        return max(self.distance(racer, seconds) for racer in data)

    def winning_points(self, data: Data, seconds: int) -> int:
        points = [0] * len(data)
        for second in range(1, seconds + 1):
            distances = [self.distance(racer, second) for racer in data]
            lead = max(distances)
            for i, distance in enumerate(distances):
                points[i] += distance == lead
        return max(points)

    def part1(self, data: Data) -> int:
        return self.winning_distance(data, 2503)

    def part2(self, data: Data) -> int:
        return self.winning_points(data, 2503)


solution = Puzzle(year=2015, day=14, title="Reindeer Olympics")
