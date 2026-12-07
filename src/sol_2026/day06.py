"""2026 Day 6: locate lights in the tangled airfield grid."""

from collections import deque
from math import isqrt

from src.solution import Solution

type Data = dict[int, set[int]]
type Point = tuple[int, int]


def distances(graph: Data, start: int) -> dict[int, int]:
    """Find the shortest wire distance from one light to every other light."""
    result = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for neighbor in graph[light]:
            if neighbor not in result:
                result[neighbor] = result[light] + 1
                queue.append(neighbor)
    return result


def coordinates(graph: Data) -> dict[int, Point]:
    """Place a square grid using distances from two adjacent corners."""
    side = isqrt(len(graph))
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    if side < 2 or side * side != len(graph) or len(corners) != 4:
        raise ValueError("expected a square grid of lights")
    first = distances(graph, corners[0])
    if len(first) != len(graph):
        raise ValueError("expected a connected grid")
    adjacent = next(
        (corner for corner in corners[1:] if first[corner] == side - 1), None
    )
    if adjacent is None:
        raise ValueError("could not find adjacent corners")
    second = distances(graph, adjacent)
    return {
        light: (
            (first[light] + second[light] - side + 1) // 2,
            (first[light] - second[light] + side - 1) // 2,
        )
        for light in graph
    }


def locate(graph: Data, pins: dict[int, Point], target: int) -> Point:
    """Orient the grid to the known lights and locate the target light."""
    points = coordinates(graph)
    anchor = next(iter(pins))
    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):

                def transform(
                    point: Point, swap: bool = swap, sx: int = sx, sy: int = sy
                ) -> Point:
                    x, y = point[::-1] if swap else point
                    return sx * x, sy * y

                x, y = transform(points[anchor])
                dx, dy = pins[anchor][0] - x, pins[anchor][1] - y
                if all(
                    (x + dx, y + dy) == expected
                    for light, expected in pins.items()
                    for x, y in [transform(points[light])]
                ):
                    x, y = transform(points[target])
                    return x + dx, y + dy
    raise ValueError("reference lights do not match the grid")


class Puzzle(Solution[Data]):
    """Find the center and orient the lighting grid."""

    def parse(self, text: str) -> Data:
        """Read the undirected wire connections."""
        graph: Data = {}
        for line in text.splitlines():
            source, targets = line.split("-")
            light = int(source)
            for target in targets.split(","):
                neighbor = int(target)
                graph.setdefault(light, set()).add(neighbor)
                graph.setdefault(neighbor, set()).add(light)
        return graph

    def part1(self, data: Data) -> int:
        """Find the light at the center of the square."""
        center = isqrt(len(data)) // 2
        return next(
            light
            for light, point in coordinates(data).items()
            if point == (center, center)
        )

    def part2(self, data: Data) -> str | None:
        """Find light 2026 relative to the three given reference lights."""
        if 2026 not in data:
            return None
        x, y = locate(data, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026)
        return f"{x},{y}"


solution = Puzzle(year=2026, day=6, title="Obscured Airfield")
