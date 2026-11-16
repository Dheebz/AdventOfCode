"""2019 Day 3: Crossed Wires."""

import re

from src.solution import Solution

type Data = tuple[list[tuple[str, int]], list[tuple[str, int]]]
type Coordinate = tuple[int, int]
DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if len(lines) != 2:
            raise ValueError("expected two wires")
        wires = []
        for line in lines:
            wire = []
            for item in line.split(","):
                if not re.fullmatch(r"[UDLR]\d+", item) or int(item[1:]) < 1:
                    raise ValueError("invalid wire movement")
                wire.append((item[0], int(item[1:])))
            wires.append(wire)
        return wires[0], wires[1]

    def trace(self, wire: list[tuple[str, int]]) -> dict[Coordinate, int]:
        """Record the first step count at each non-origin wire coordinate."""
        x = y = steps = 0
        visited = {}
        for direction, distance in wire:
            dx, dy = DIRECTIONS[direction]
            for _ in range(distance):
                x, y = x + dx, y + dy
                steps += 1
                if (x, y) != (0, 0):
                    # Later revisits cannot improve the combined-step distance.
                    visited.setdefault((x, y), steps)
        return visited

    def crossings(
        self, data: Data
    ) -> tuple[dict[Coordinate, int], dict[Coordinate, int], set[Coordinate]]:
        first, second = map(self.trace, data)
        common = first.keys() & second.keys()
        if not common:
            raise ValueError("wires do not cross")
        return first, second, common

    def part1(self, data: Data) -> int:
        _, _, common = self.crossings(data)
        return min(abs(x) + abs(y) for x, y in common)

    def part2(self, data: Data) -> int:
        first, second, common = self.crossings(data)
        return min(first[position] + second[position] for position in common)


solution = Puzzle(year=2019, day=3, title="Crossed Wires")
