"""2017 Day 14: Disk Defragmentation."""

from src.sol_2017.day10 import knot_hash
from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        key = text.strip()
        if not key or not key.isascii():
            raise ValueError("expected a nonempty ASCII key")
        return key

    def used(self, data: str) -> set[Coordinate]:
        squares = set()
        for y in range(128):
            value = int(knot_hash(f"{data}-{y}"), 16)
            squares.update((x, y) for x in range(128) if value & (1 << (127 - x)))
        return squares

    def part1(self, data: str) -> int:
        return len(self.used(data))

    def part2(self, data: str) -> int:
        squares = self.used(data)
        regions = 0
        while squares:
            pending = [squares.pop()]
            regions += 1
            while pending:
                x, y = pending.pop()
                for position in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if position in squares:
                        squares.remove(position)
                        pending.append(position)
        return regions


solution = Puzzle(year=2017, day=14, title="Disk Defragmentation")
