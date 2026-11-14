"""2019 Day 6: Universal Orbit Map."""

from collections import deque

from src.solution import Solution

type Data = dict[str, str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        parents = {}
        for number, line in enumerate(text.splitlines(), 1):
            parts = line.split(")")
            if (
                len(parts) != 2
                or not all(part.isascii() and part.isalnum() for part in parts)
                or parts[0] == parts[1]
                or parts[1] in parents
            ):
                raise ValueError(f"line {number}: invalid orbit")
            parents[parts[1]] = parts[0]
        return parents

    def part1(self, data: Data) -> int:
        total = 0
        for body in data:
            seen = set()
            while body in data:
                if body in seen:
                    raise ValueError("cyclic orbit map")
                seen.add(body)
                body = data[body]
                total += 1
        return total

    def part2(self, data: Data) -> int:
        if "YOU" not in data or "SAN" not in data:
            raise ValueError("missing YOU or SAN")
        graph: dict[str, set[str]] = {}
        for child, parent in data.items():
            graph.setdefault(child, set()).add(parent)
            graph.setdefault(parent, set()).add(child)
        start, target = data["YOU"], data["SAN"]
        queue = deque([(start, 0)])
        seen = {start}
        while queue:
            current, distance = queue.popleft()
            if current == target:
                return distance
            for neighbor in graph[current] - seen:
                seen.add(neighbor)
                queue.append((neighbor, distance + 1))
        raise ValueError("YOU and SAN have no common orbit")


solution = Puzzle(year=2019, day=6, title="Universal Orbit Map")
