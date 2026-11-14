"""2019 Day 20: Donut Maze."""

from collections import defaultdict, deque

from src.solution import Solution

type Coordinate = tuple[int, int]
type Data = tuple[
    set[Coordinate], dict[Coordinate, tuple[Coordinate, bool]], Coordinate, Coordinate
]
DIRECTIONS = ((0, -1), (-1, 0), (1, 0), (0, 1))


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        cells = {
            (x, y): char for y, line in enumerate(lines) for x, char in enumerate(line)
        }
        floor = {position for position, char in cells.items() if char == "."}
        if not floor:
            raise ValueError("maze has no floor")
        min_x, max_x = min(x for x, _ in floor), max(x for x, _ in floor)
        min_y, max_y = min(y for _, y in floor), max(y for _, y in floor)
        labels: dict[str, list[Coordinate]] = defaultdict(list)
        for x, y in floor:
            for dx, dy in DIRECTIONS:
                first = cells.get((x + dx, y + dy), " ")
                second = cells.get((x + 2 * dx, y + 2 * dy), " ")
                if (
                    first.isascii()
                    and first.isupper()
                    and second.isascii()
                    and second.isupper()
                ):
                    label = second + first if dx < 0 or dy < 0 else first + second
                    labels[label].append((x, y))
        if len(labels.get("AA", [])) != 1 or len(labels.get("ZZ", [])) != 1:
            raise ValueError("expected one entrance and exit")
        portals = {}
        for label, points in labels.items():
            if label in {"AA", "ZZ"}:
                continue
            if len(points) != 2:
                raise ValueError(f"portal {label} must have two entrances")
            a, b = points
            for source, destination in ((a, b), (b, a)):
                outer = source[0] in (min_x, max_x) or source[1] in (min_y, max_y)
                portals[source] = (destination, outer)
        return floor, portals, labels["AA"][0], labels["ZZ"][0]

    def distance(self, data: Data, *, recursive: bool) -> int:
        """Find the shortest route, including recursive portal levels when enabled."""
        floor, portals, start, end = data
        queue = deque([(start, 0, 0)])
        seen = {(start, 0)}
        while queue:
            (x, y), level, steps = queue.popleft()
            if (x, y) == end and level == 0:
                return steps
            for dx, dy in DIRECTIONS:
                neighbor = (x + dx, y + dy)
                if (
                    neighbor in floor
                    and (level == 0 or neighbor not in (start, end))
                    and (neighbor, level) not in seen
                ):
                    seen.add((neighbor, level))
                    queue.append((neighbor, level, steps + 1))
            if (x, y) in portals:
                destination, outer = portals[x, y]
                # Entering an inner portal descends one level; outer portals
                # ascend and cannot be used to leave level zero.
                next_level = level + (-1 if outer else 1) if recursive else 0
                if next_level >= 0 and (destination, next_level) not in seen:
                    seen.add((destination, next_level))
                    queue.append((destination, next_level, steps + 1))
        raise ValueError("maze exit is unreachable")

    def part1(self, data: Data) -> int:
        return self.distance(data, recursive=False)

    def part2(self, data: Data) -> int:
        return self.distance(data, recursive=True)


solution = Puzzle(year=2019, day=20, title="Donut Maze")
