"""Advent of Code 2024 Day 06: Guard Gallivant."""

from __future__ import annotations

from src.solution import Solution

Direction = tuple[int, int]

Point = tuple[int, int]

Data = tuple[set[Point], Point, Direction, int, int]


def parse_input(raw: str) -> Data:
    """Parse the guard grid into obstacles, starting position, and facing direction.

    Args:
        raw: Grid diagram with ``#`` for obstacles and ``^v<>`` for the guard.

    Returns:
        Tuple containing the obstacle set, starting position, facing vector, row
        count, and column count.
    """
    grid = raw.strip().splitlines()
    rows = len(grid)
    cols = len(grid[0])
    obstacles: set[Point] = set()
    start: Point = (0, 0)
    dir_vector: Direction = (-1, 0)
    facing_lookup = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}
    for r, line in enumerate(grid):
        for c, ch in enumerate(line):
            if ch == "#":
                obstacles.add((r, c))
            elif ch in facing_lookup:
                start = (r, c)
                dir_vector = facing_lookup[ch]
    return obstacles, start, dir_vector, rows, cols


DIRS: list[Direction] = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def turn_right(direction: Direction) -> Direction:
    """Rotate the guard's facing vector clockwise.

    Args:
        direction: Current facing vector.

    Returns:
        Vector after rotating 90 degrees clockwise.
    """
    idx = DIRS.index(direction)
    return DIRS[(idx + 1) % 4]


def simulate(
    obstacles: set[Point],
    start: Point,
    direction: Direction,
    rows: int,
    cols: int,
) -> tuple[set[Point], bool]:
    """Trace the guard movement until it either loops or exits the grid.

    Args:
        obstacles: Coordinates that cannot be entered.
        start: Guard starting coordinate.
        direction: Initial direction vector from `parse_input`.
        rows: Number of grid rows.
        cols: Number of grid columns.

    Returns:
        Pair where the first element is all visited tiles and the second is
        True if a loop was detected.
    """
    pos = start
    dir_vec = direction
    visited: set[Point] = {start}
    seen_states: set[tuple[Point, Direction]] = set()
    while True:
        state = (pos, dir_vec)
        if state in seen_states:
            return visited, True
        seen_states.add(state)

        dr, dc = dir_vec
        nr, nc = pos[0] + dr, pos[1] + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            return visited, False
        if (nr, nc) in obstacles:
            dir_vec = turn_right(dir_vec)
            continue
        pos = (nr, nc)
        visited.add(pos)


def solve_part_one(data: Data) -> int:
    """Count unique tiles visited before the guard exits or repeats a state.

    Args:
        data: Parsed tuple from `parse_input`.

    Returns:
        Number of unique tiles visited before exiting or detecting a loop.
    """
    obstacles, start, direction, rows, cols = data
    visited, _ = simulate(obstacles, start, direction, rows, cols)
    return len(visited)


def solve_part_two(data: Data) -> int:
    """Count how many additional blocks force the guard into a loop.

    Args:
        data: Parsed tuple from `parse_input`.

    Returns:
        Number of candidate block positions that create a loop.
    """
    obstacles, start, direction, rows, cols = data
    visited, _ = simulate(obstacles, start, direction, rows, cols)
    # An obstacle outside the original path can never be encountered before
    # the first divergence, so only visited cells can change the outcome.
    candidates = [
        point for point in visited if point != start and point not in obstacles
    ]
    loop_positions = 0
    for block in candidates:
        new_obstacles = set(obstacles)
        new_obstacles.add(block)
        _, loops = simulate(new_obstacles, start, direction, rows, cols)
        if loops:
            loop_positions += 1
    return loop_positions


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=6, title="Guard Gallivant")
