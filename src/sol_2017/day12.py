"""2017 Day 12: Digital Plumber."""

from src.solution import Solution

type Data = dict[int, set[int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        graph: Data = {}
        for number, line in enumerate(text.splitlines(), 1):
            try:
                head, tail = line.split(" <-> ")
                vertex = int(head)
                neighbors = {int(part) for part in tail.split(", ")}
                if vertex in graph:
                    raise ValueError
            except ValueError as error:
                raise ValueError(f"line {number}: invalid graph line") from error
            graph[vertex] = neighbors
        if any(
            neighbor not in graph or node not in graph[neighbor]
            for node, neighbors in graph.items()
            for neighbor in neighbors
        ):
            raise ValueError("connections must be listed in both directions")
        return graph

    def group(self, data: Data, start: int) -> set[int]:
        seen = {start}
        pending = [start]
        while pending:
            for neighbor in data[pending.pop()]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    pending.append(neighbor)
        return seen

    def part1(self, data: Data) -> int:
        if 0 not in data:
            raise ValueError("missing program 0")
        return len(self.group(data, 0))

    def part2(self, data: Data) -> int:
        remaining = set(data)
        count = 0
        while remaining:
            remaining -= self.group(data, next(iter(remaining)))
            count += 1
        return count


solution = Puzzle(year=2017, day=12, title="Digital Plumber")
