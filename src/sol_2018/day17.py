"""2018 Day 17: Reservoir Research."""

import re

from src.solution import Solution

type Coordinate = tuple[int, int]
LINE = re.compile(r"([xy])=(\d+), ([xy])=(\d+)\.\.(\d+)")


class Puzzle(Solution[set[Coordinate]]):
    def parse(self, text: str) -> set[Coordinate]:
        clay = set()
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid clay vein")
            fixed_axis, fixed, varying_axis, low, high = match.groups()
            if fixed_axis == varying_axis or int(low) > int(high):
                raise ValueError(f"line {number}: invalid clay vein")
            for value in range(int(low), int(high) + 1):
                clay.add(
                    (int(fixed), value) if fixed_axis == "x" else (value, int(fixed))
                )
        if not clay:
            raise ValueError("no clay")
        return clay

    def water(self, clay: set[Coordinate]) -> tuple[set[Coordinate], set[Coordinate]]:
        """Simulate flowing and retained water until all reachable spills settle.

        Returns:
            Sets of flowing and settled coordinates, respectively.
        """
        lowest = max(y for _, y in clay)
        flowing: set[Coordinate] = set()
        settled: set[Coordinate] = set()
        sources = [(500, 0)]
        while sources:
            x, y = sources.pop()
            while y <= lowest and (x, y + 1) not in clay and (x, y + 1) not in settled:
                flowing.add((x, y))
                y += 1
            if y > lowest:
                continue
            while y >= 0:
                flowing.add((x, y))
                edges = []
                for direction in (-1, 1):
                    edge = x
                    blocked = False
                    while True:
                        next_x = edge + direction
                        if (next_x, y) in clay:
                            blocked = True
                            break
                        edge = next_x
                        flowing.add((edge, y))
                        if (edge, y + 1) not in clay and (edge, y + 1) not in settled:
                            break
                    edges.append((edge, blocked))
                (left, left_blocked), (right, right_blocked) = edges
                if left_blocked and right_blocked:
                    # Only a row bounded by clay on both sides can retain water;
                    # that new support may allow the row above to settle too.
                    row = {(xx, y) for xx in range(left, right + 1)}
                    settled |= row
                    flowing -= row
                    y -= 1
                else:
                    for edge, blocked in edges:
                        if not blocked and (edge, y + 1) not in flowing:
                            sources.append((edge, y))
                    break
        return flowing, settled

    def part1(self, data: set[Coordinate]) -> int:
        minimum, maximum = min(y for _, y in data), max(y for _, y in data)
        flowing, settled = self.water(data)
        return sum(minimum <= y <= maximum for _, y in flowing | settled)

    def part2(self, data: set[Coordinate]) -> int:
        minimum, maximum = min(y for _, y in data), max(y for _, y in data)
        return sum(minimum <= y <= maximum for _, y in self.water(data)[1])


solution = Puzzle(year=2018, day=17, title="Reservoir Research")
