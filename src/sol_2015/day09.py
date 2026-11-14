"""2015 Day 9: All in a Single Night."""

from itertools import permutations

from src.solution import Solution

type Data = dict[tuple[str, str], int]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        routes: Data = {}
        for number, line in enumerate(text.splitlines(), 1):
            parts = line.split()
            if len(parts) != 5 or parts[1] != "to" or parts[3] != "=":
                raise ValueError(f"line {number}: invalid route")
            a, b = parts[0], parts[2]
            try:
                distance = int(parts[4])
            except ValueError as error:
                raise ValueError(f"line {number}: invalid distance") from error
            if a == b or distance < 0 or (a, b) in routes:
                raise ValueError(f"line {number}: invalid or duplicate route")
            routes[a, b] = routes[b, a] = distance
        return routes

    def distances(self, data: Data) -> list[int]:
        cities = {city for route in data for city in route}
        distances = [
            sum(data[a, b] for a, b in zip(route, route[1:], strict=False))
            for route in permutations(cities)
            if all((a, b) in data for a, b in zip(route, route[1:], strict=False))
        ]
        if not cities or not distances:
            raise ValueError("no complete route")
        return distances

    def part1(self, data: Data) -> int:
        return min(self.distances(data))

    def part2(self, data: Data) -> int:
        return max(self.distances(data))


solution = Puzzle(year=2015, day=9, title="All in a Single Night")
