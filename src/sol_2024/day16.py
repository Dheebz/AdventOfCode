"""Advent of Code 2024 Day 16: Reindeer Maze."""

from __future__ import annotations

import heapq

from src.solution import Solution

Grid = list[str]

State = tuple[int, int, int]

DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

TURN_COST = 1000

STEP_COST = 1


def parse_input(raw: str) -> tuple[Grid, tuple[int, int], tuple[int, int]]:
    """Extract the grid, start, and end positions.

    Args:
        raw: Puzzle input with the maze diagram.

    Returns:
        Tuple containing the grid, start coordinates, and end coordinates.
    """
    grid = raw.strip().splitlines()
    start = end = (0, 0)
    for r, line in enumerate(grid):
        for c, ch in enumerate(line):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                end = (r, c)
    return grid, start, end


def dijkstra(
    grid: Grid, starts: list[State], *, reverse: bool = False
) -> dict[State, int]:
    """Run Dijkstra's algorithm over the grid with turning costs.

    Args:
        grid: Maze layout with walls marked as '#'.
        starts: Initial states to seed the search (row, col, direction).
        reverse: Traverse incoming movement edges to measure cost to a goal.

    Returns:
        Mapping from state to minimum traveled cost.
    """
    rows, cols = len(grid), len(grid[0])
    dist: dict[State, int] = {}
    pq: list[tuple[int, State]] = []
    for s in starts:
        dist[s] = 0
        heapq.heappush(pq, (0, s))

    while pq:
        cost, state = heapq.heappop(pq)
        if cost != dist[state]:
            continue
        r, c, d = state

        # Reversing movement preserves the facing direction while following
        # incoming edges; turn edges have the same cost in both directions.
        dr, dc = DIRECTIONS[d]
        nr, nc = (r - dr, c - dc) if reverse else (r + dr, c + dc)
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            nstate = (nr, nc, d)
            ncost = cost + STEP_COST
            if ncost < dist.get(nstate, float("inf")):
                dist[nstate] = ncost
                heapq.heappush(pq, (ncost, nstate))

        for turn in (-1, 1):
            nd = (d + turn) % 4
            nstate = (r, c, nd)
            ncost = cost + TURN_COST
            if ncost < dist.get(nstate, float("inf")):
                dist[nstate] = ncost
                heapq.heappush(pq, (ncost, nstate))

    return dist


def solve(grid: Grid, start: tuple[int, int], end: tuple[int, int]) -> tuple[int, int]:
    """Find the shortest path and count tiles that lie on some optimal path.

    Args:
        grid: Maze layout with walls.
        start: Starting coordinates.
        end: Goal coordinates.

    Returns:
        Tuple of (minimum cost, number of tiles reachable with that cost).
    """
    start_state = (start[0], start[1], 0)  # facing east
    dist_from_start = dijkstra(grid, [start_state])

    best_score = min(
        dist for (r, c, _), dist in dist_from_start.items() if (r, c) == end
    )

    # Any final orientation is valid. Reverse distances let us identify states
    # on an optimal route without storing or enumerating all shortest paths.
    end_states = [(end[0], end[1], d) for d in range(4)]
    dist_to_end = dijkstra(grid, end_states, reverse=True)

    best_tiles: set[tuple[int, int]] = set()
    for (r, c, d), d_start in dist_from_start.items():
        total = d_start + dist_to_end.get((r, c, d), float("inf"))
        if total == best_score:
            best_tiles.add((r, c))
    return best_score, len(best_tiles)


def solve_part_one(data: tuple[Grid, tuple[int, int], tuple[int, int]]) -> int:
    """Compute the minimum rectangular path cost.

    Args:
        data: Parsed grid and start/end coordinates.

    Returns:
        Minimum cost from start to end respecting rotation penalties.
    """
    grid, start, end = data
    result, _ = solve(grid, start, end)
    return result


def solve_part_two(data: tuple[Grid, tuple[int, int], tuple[int, int]]) -> int:
    """Count how many tiles exist on some optimal path.

    Args:
        data: Parsed grid and start/end coordinates.

    Returns:
        Number of grid tiles that can lie on an optimal cost path.
    """
    grid, start, end = data
    _, tiles = solve(grid, start, end)
    return tiles


class Puzzle(Solution[tuple[Grid, tuple[int, int], tuple[int, int]]]):
    def parse(self, text: str) -> tuple[Grid, tuple[int, int], tuple[int, int]]:
        return parse_input(text)

    def part1(self, data: tuple[Grid, tuple[int, int], tuple[int, int]]) -> int:
        return solve_part_one(data)

    def part2(self, data: tuple[Grid, tuple[int, int], tuple[int, int]]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=16, title="Reindeer Maze")
