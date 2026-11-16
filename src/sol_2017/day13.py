"""2017 Day 13: Packet Scanners."""

from itertools import count

from src.solution import Solution

type Data = list[tuple[int, int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        layers = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                depth, size = map(int, line.split(": "))
                if depth < 0 or size < 1 or any(old == depth for old, _ in layers):
                    raise ValueError
            except ValueError as error:
                raise ValueError(f"line {number}: invalid scanner") from error
            layers.append((depth, size))
        return layers

    def caught(self, depth: int, size: int, delay: int = 0) -> bool:
        return size == 1 or (depth + delay) % (2 * (size - 1)) == 0

    def part1(self, data: Data) -> int:
        return sum(depth * size for depth, size in data if self.caught(depth, size))

    def part2(self, data: Data) -> int:
        """Find the first safe delay, assuming a safe delay exists.

        A range-one scanner is rejected explicitly; other unsatisfiable sets of
        scanner periods would make the unbounded delay search continue forever.
        """
        if any(size == 1 for _, size in data):
            raise ValueError("a range-one scanner always catches the packet")
        return next(
            delay
            for delay in count()
            if not any(self.caught(depth, size, delay) for depth, size in data)
        )


solution = Puzzle(year=2017, day=13, title="Packet Scanners")
