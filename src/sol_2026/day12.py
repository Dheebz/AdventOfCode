"""2026 Day 12: Unfathomable Workshop."""

import re
from heapq import heappop, heappush

from src.solution import Solution

type Point = tuple[int, int]
type Graph = dict[Point, dict[Point, int]]
type Grid = tuple[str, ...]
type Data = dict[str, tuple[Grid, Grid]]


def summarize(graph: Graph, size: int) -> Graph:
    """Keep shortest paths between distinct outer doorways.

    A route through this room enters and leaves at boundary tiles. Replacing
    its interior by the distance between each reachable pair preserves the
    cost of every shortest crossing when neighboring rooms are joined.
    """
    boundary = {p for p in graph if 0 in p or size - 1 in p}
    if size == 1:
        return graph
    result: Graph = {}
    for start in boundary:
        distances = {start: 0}
        queue = [(0, start)]
        while queue:
            distance, point = heappop(queue)
            if distances[point] != distance:
                continue
            if point != start and point in boundary:
                result.setdefault(start, {})[point] = distance
            for neighbor, cost in graph[point].items():
                total = distance + cost
                if neighbor not in distances or total < distances[neighbor]:
                    distances[neighbor] = total
                    heappush(queue, (total, neighbor))
    return result


def mundane(grid: Grid) -> Graph:
    """Connect doors through reachable floor tiles in a single room."""
    floors = {
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == "."
    }
    graph = {
        (r, c): {
            p: 1
            for p in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
            if p in floors
        }
        for r, c in floors
    }
    return summarize(graph, len(grid))


def deploy(grid: Grid, rooms: dict[str, Graph], size: int) -> Graph:
    """Place each child's doorway graph and join aligned doors across seams."""
    graph: Graph = {}
    for r, row in enumerate(grid):
        for c, name in enumerate(row):
            top, left = r * size, c * size
            for (y, x), edges in rooms[name].items():
                graph[top + y, left + x] = {
                    (top + a, left + b): cost for (a, b), cost in edges.items()
                }
    for (y, x), edges in graph.items():
        for seam, neighbor in (
            (x % size == size - 1, (y, x + 1)),
            (y % size == size - 1, (y + 1, x)),
        ):
            if seam and neighbor in graph:
                edges[neighbor] = graph[neighbor][y, x] = 1
    return summarize(graph, size * len(grid))


class Puzzle(Solution[Data]):
    """Find the shortest crossing after eight recursive expansions."""

    def parse(self, text: str) -> Data:
        """Read each named room and validate both grids and all room references."""
        rooms: Data = {}
        blocks = re.split(r'(?m)^Room "(.)":\n', text.strip().replace("\r\n", "\n"))
        if blocks[0] or len(blocks) == 1:
            raise ValueError("expected a room header")
        for name, body in zip(blocks[1::2], blocks[2::2], strict=True):
            if name in rooms:
                raise ValueError(f"duplicate room {name!r}")
            layout, maze = body.strip().split("\n\n")
            rooms[name] = tuple(layout.splitlines()), tuple(maze.splitlines())
        first_layout, first_maze = next(iter(rooms.values()))
        if "T" not in rooms or any(
            len(grid) != size
            or any(len(row) != size or set(row) - allowed for row in grid)
            for layout, maze in rooms.values()
            for grid, allowed, size in (
                (layout, set(rooms), len(first_layout)),
                (maze, set(".#"), len(first_maze)),
            )
        ):
            raise ValueError("invalid workshop schematic")
        return rooms

    def part1(self, data: Data) -> int:
        """Compose doorway distances for eight expansions of the initial layout."""
        rooms = {name: mundane(maze) for name, (_, maze) in data.items()}
        side = len(data["T"][0])
        size = len(data["T"][1])
        for _ in range(8):
            rooms = {
                name: deploy(layout, rooms, size) for name, (layout, _) in data.items()
            }
            size *= side
        graph = deploy(data["T"][0], rooms, size)
        last = size * side - 1
        if last == 0 and graph:
            return 0
        crossings = [
            cost
            for (_, x), edges in graph.items()
            if x == 0
            for (_, end_x), cost in edges.items()
            if end_x == last
        ]
        if crossings:
            return min(crossings)
        raise ValueError("no route across the workshop")

    def part2(self, data: Data) -> None:
        """The final day has no second puzzle."""
        return None


solution = Puzzle(year=2026, day=12, title="Unfathomable Workshop")
