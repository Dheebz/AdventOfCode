"""2016 Day 24: Air Duct Spelunking."""

from collections import deque
from itertools import permutations

from src.solution import Solution

type Coordinate = tuple[int, int]
type Data = tuple[set[Coordinate], dict[str, Coordinate]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(len(line) != len(lines[0]) for line in lines)
        ):
            raise ValueError("expected a rectangular maze")
        floor = set()
        targets = {}
        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                if char == "#":
                    continue
                if char == ".":
                    floor.add((x, y))
                elif char in "0123456789" and char not in targets:
                    floor.add((x, y))
                    targets[char] = (x, y)
                else:
                    raise ValueError("invalid or duplicate maze location")
        if "0" not in targets:
            raise ValueError("maze must have a starting location 0")
        return floor, targets

    def shortest(self, data: Data, *, return_home: bool) -> int:
        """Find a shortest target tour using pairwise maze distances.

        The final permutation search is factorial in the number of targets;
        puzzle inputs have at most ten labelled locations.
        """
        floor, targets = data
        distances = {}
        for label, start in targets.items():
            seen = {start: 0}
            queue = deque([start])
            while queue:
                x, y = queue.popleft()
                for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if neighbor in floor and neighbor not in seen:
                        seen[neighbor] = seen[x, y] + 1
                        queue.append(neighbor)
            for other, location in targets.items():
                if location not in seen:
                    raise ValueError("maze targets are disconnected")
                distances[label, other] = seen[location]
        routes = permutations(label for label in targets if label != "0")
        return min(
            sum(distances[a, b] for a, b in zip(route, route[1:], strict=False))
            for tail in routes
            for route in [("0", *tail, *(("0",) if return_home else ()))]
        )

    def part1(self, data: Data) -> int:
        return self.shortest(data, return_home=False)

    def part2(self, data: Data) -> int:
        return self.shortest(data, return_home=True)


solution = Puzzle(year=2016, day=24, title="Air Duct Spelunking")
