"""2023 Day 23: A Long Walk."""

from __future__ import annotations

from src.solution import Solution

Grid = list[str]

Point = tuple[int, int]

Graph = dict[Point, list[tuple[Point, int]]]

DIRECTIONS = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}


def parse_input(raw: str) -> Grid:
    """Return trail map."""
    return raw.strip().splitlines()


def neighbors(grid: Grid, r: int, c: int, allow_slopes: bool) -> list[Point]:
    """Return reachable neighbors from a tile."""
    rows, cols = len(grid), len(grid[0])
    ch = grid[r][c]
    if allow_slopes:
        moves: list[tuple[int, int]] = list(DIRECTIONS.values())
    else:
        moves = [DIRECTIONS[ch]] if ch in DIRECTIONS else list(DIRECTIONS.values())
    result = []
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            continue
        if grid[nr][nc] == "#":
            continue
        result.append((nr, nc))
    return result


def build_graph(grid: Grid, allow_slopes: bool) -> tuple[Graph, Point, Point]:
    """Compress corridors into weighted edges between decision points.

    Slope tiles remain nodes when their outgoing direction is enforced, so a
    corridor cannot hide a one-way decision during the longest-path search.
    """
    rows, cols = len(grid), len(grid[0])
    start = (0, grid[0].index("."))
    end = (rows - 1, grid[-1].index("."))
    nodes: set[Point] = {start, end}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                continue
            nbrs = neighbors(grid, r, c, allow_slopes)
            if len(nbrs) != 2 or (not allow_slopes and grid[r][c] in DIRECTIONS):
                nodes.add((r, c))

    graph: Graph = {node: [] for node in nodes}
    for node in nodes:
        for nr, nc in neighbors(grid, node[0], node[1], allow_slopes):
            length = 1
            cur = (nr, nc)
            prev = node
            while cur not in nodes:
                next_steps = [
                    p
                    for p in neighbors(grid, cur[0], cur[1], allow_slopes)
                    if p != prev
                ]
                if not next_steps:
                    break
                prev, cur = cur, next_steps[0]
                length += 1
            if cur in nodes:
                graph[node].append((cur, length))
    return graph, start, end


def longest_path(graph: Graph, start: Point, end: Point) -> int:
    """DFS for longest path without revisiting nodes."""
    best = 0
    stack = [(start, 0, {start})]
    while stack:
        node, dist, seen = stack.pop()
        if node == end:
            best = max(best, dist)
            continue
        for nxt, length in graph[node]:
            if nxt not in seen:
                stack.append((nxt, dist + length, seen | {nxt}))
    return best


def solve_part_one(grid: Grid) -> int:
    """Longest path obeying slopes."""
    graph, start, end = build_graph(grid, allow_slopes=False)
    return longest_path(graph, start, end)


def solve_part_two(grid: Grid) -> int:
    """Longest path treating slopes as normal trails."""
    graph, start, end = build_graph(grid, allow_slopes=True)
    return longest_path(graph, start, end)


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=23, title="A Long Walk")
