"""2020 Day 24: Lobby Layout."""

from collections import Counter

from src.solution import Solution

type Coordinate = tuple[int, int]
DIRECTIONS: dict[str, Coordinate] = {
    "e": (1, 0),
    "w": (-1, 0),
    "ne": (1, -1),
    "nw": (0, -1),
    "se": (0, 1),
    "sw": (-1, 1),
}


class Puzzle(Solution[list[list[str]]]):
    def parse(self, text: str) -> list[list[str]]:
        paths = []
        for number, line in enumerate(text.splitlines(), 1):
            path = []
            index = 0
            while index < len(line):
                step = line[index : index + (2 if line[index] in "ns" else 1)]
                if step not in DIRECTIONS:
                    raise ValueError(f"line {number}: invalid hex direction")
                path.append(step)
                index += len(step)
            if not path:
                raise ValueError(f"line {number}: empty path")
            paths.append(path)
        return paths

    def black_tiles(self, data: list[list[str]]) -> set[Coordinate]:
        black: set[Coordinate] = set()
        for path in data:
            x = sum(DIRECTIONS[step][0] for step in path)
            y = sum(DIRECTIONS[step][1] for step in path)
            if (x, y) in black:
                black.remove((x, y))
            else:
                black.add((x, y))
        return black

    def evolve(self, black: set[Coordinate], days: int) -> int:
        black = black.copy()
        for _ in range(days):
            counts = Counter(
                (x + dx, y + dy) for x, y in black for dx, dy in DIRECTIONS.values()
            )
            black = {
                point
                for point, count in counts.items()
                if count == 2 or (count == 1 and point in black)
            }
        return len(black)

    def part1(self, data: list[list[str]]) -> int:
        return len(self.black_tiles(data))

    def part2(self, data: list[list[str]]) -> int:
        return self.evolve(self.black_tiles(data), 100)


solution = Puzzle(year=2020, day=24, title="Lobby Layout")
