"""2018 Day 9: Marble Mania."""

import re
from collections import deque

from src.solution import Solution


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        match = re.fullmatch(
            r"(\d+) players; last marble is worth (\d+) points", text.strip()
        )
        if not match or int(match[1]) < 1:
            raise ValueError("expected players and last marble")
        return int(match[1]), int(match[2])

    def high_score(self, players: int, last: int) -> int:
        circle = deque([0])
        scores = [0] * players
        for marble in range(1, last + 1):
            if marble % 23 == 0:
                circle.rotate(7)
                scores[(marble - 1) % players] += marble + circle.pop()
                circle.rotate(-1)
            else:
                circle.rotate(-1)
                circle.append(marble)
        return max(scores)

    def part1(self, data: tuple[int, int]) -> int:
        return self.high_score(*data)

    def part2(self, data: tuple[int, int]) -> int:
        return self.high_score(data[0], data[1] * 100)


solution = Puzzle(year=2018, day=9, title="Marble Mania")
