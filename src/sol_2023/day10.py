"""2023 Day 10: Pipe Maze."""

from __future__ import annotations

from collections import deque

from src.solution import Solution

Grid = list[str]

Point = tuple[int, int]

CONNECTIONS: dict[str, list[Point]] = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
    "7": [(1, 0), (0, -1)],
    "F": [(1, 0), (0, 1)],
}


def parse_input(raw: str) -> Grid:
    """Return map grid."""
    return raw.strip().splitlines()


def find_start(grid: Grid) -> Point:
    """Locate S."""
    for r, row in enumerate(grid):
        c = row.find("S")
        if c != -1:
            return (r, c)
    raise ValueError("Start not found")


def valid_neighbors(point: Point, grid: Grid) -> list[Point]:
    """Neighbors connected to start."""
    r, c = point
    rows, cols = len(grid), len(grid[0])
    neighbors: list[Point] = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            continue
        ch = grid[nr][nc]
        if ch in CONNECTIONS and (-dr, -dc) in CONNECTIONS[ch]:
            neighbors.append((nr, nc))
    return neighbors


def determine_start_char(neighbors: list[Point], start: Point) -> str:
    """Infer the pipe shape for the start tile."""
    dirs = []
    for nr, nc in neighbors:
        dr = nr - start[0]
        dc = nc - start[1]
        dirs.append((dr, dc))
    dirs_set = set(dirs)
    for ch, conns in CONNECTIONS.items():
        if set(conns) == dirs_set:
            return ch
    raise ValueError("No matching start shape")


def trace_loop(grid: Grid) -> tuple[set[Point], str]:
    """Return set of loop points and the inferred start char."""
    start = find_start(grid)
    neighbors = valid_neighbors(start, grid)
    start_char = determine_start_char(neighbors, start)

    loop: set[Point] = {start}
    prev = start
    current = neighbors[0]
    while current != start:
        loop.add(current)
        r, c = current
        ch = grid[r][c]
        if ch == "S":
            ch = start_char
        for dr, dc in CONNECTIONS[ch]:
            nr, nc = r + dr, c + dc
            if (nr, nc) != prev and (
                grid[nr][nc] in CONNECTIONS or grid[nr][nc] == "S"
            ):
                prev, current = current, (nr, nc)
                break
    return loop, start_char


def solve_part_one(grid: Grid) -> int:
    """Farthest point distance along loop."""
    loop, _ = trace_loop(grid)
    return len(loop) // 2


def solve_part_two(grid: Grid) -> int:
    """Count enclosed tiles inside the loop."""
    loop, start_char = trace_loop(grid)
    rows, cols = len(grid), len(grid[0])

    # Double coordinates to preserve gaps between adjacent, unconnected pipes;
    # the extra border guarantees the flood-fill origin is outside the loop.
    height = rows * 2 + 1
    width = cols * 2 + 1
    walls = [[False] * width for _ in range(height)]
    for r, c in loop:
        ch = grid[r][c]
        if ch == "S":
            ch = start_char
        cy, cx = 2 * r + 1, 2 * c + 1
        walls[cy][cx] = True
        for dr, dc in CONNECTIONS[ch]:
            walls[cy + dr][cx + dc] = True

    # Flood fill outside space.
    visited = [[False] * width for _ in range(height)]
    queue = deque([(0, 0)])
    visited[0][0] = True
    while queue:
        y, x = queue.popleft()
        for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ny, nx = y + dy, x + dx
            if (
                0 <= ny < height
                and 0 <= nx < width
                and not walls[ny][nx]
                and not visited[ny][nx]
            ):
                visited[ny][nx] = True
                queue.append((ny, nx))

    inside = 0
    for r in range(rows):
        for c in range(cols):
            cy, cx = 2 * r + 1, 2 * c + 1
            if (r, c) not in loop and not visited[cy][cx]:
                inside += 1
    return inside


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=10, title="Pipe Maze")
