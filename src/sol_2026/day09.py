"""2026 Day 9: Peaceful Parlor."""

from collections import deque
from dataclasses import dataclass
from itertools import combinations

from src.solution import Solution

type Point = tuple[int, int]
type Data = tuple[str, ...]
type Neighbors = dict[Point, set[Point]]
type Paths = dict[Point, tuple[Point, int]]

UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)
TRACES = {
    "|": (UP, DOWN),
    "-": (LEFT, RIGHT),
    "F": (DOWN, RIGHT),
    "7": (DOWN, LEFT),
    "L": (UP, RIGHT),
    "J": (UP, LEFT),
}
PRINT_TIMES = {
    frozenset(TRACES[tile]): time
    for tile, time in {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}.items()
}


class InvalidBoard(ValueError):
    """The current edge choices cannot be completed."""


@dataclass
class Board:
    """Track possible edges, required edges, and open single-loop path endpoints."""

    possible: Neighbors
    joined: Neighbors
    paths: Paths | None

    def copy(self) -> Board:
        """Keep deductions independent when trying alternative trace shapes."""
        return Board(
            {point: neighbors.copy() for point, neighbors in self.possible.items()},
            {point: neighbors.copy() for point, neighbors in self.joined.items()},
            None if self.paths is None else self.paths.copy(),
        )

    def disconnect(self, first: Point, second: Point, pending: deque[Point]) -> None:
        """Remove an edge from both ends and revisit the affected tiles."""
        if second in self.joined[first]:
            raise InvalidBoard("cannot discard a required trace")
        self.possible[first].remove(second)
        self.possible[second].remove(first)
        pending.extend((first, second))

    def connect(self, first: Point, second: Point, pending: deque[Point]) -> None:
        """Join adjacent tiles and rule out a shortcut that would close early."""
        if second in self.joined[first]:
            return
        if (
            second not in self.possible[first]
            or len(self.joined[first]) == 2
            or len(self.joined[second]) == 2
        ):
            raise InvalidBoard("cannot join the required trace")
        self.joined[first].add(second)
        self.joined[second].add(first)
        pending.extend((first, second))

        if self.paths is None:
            return
        first_end, first_size = self.paths.pop(first)
        second_end, second_size = self.paths.pop(second)
        if first_end == second:
            if first_size != len(self.possible):
                raise InvalidBoard("the trace closes before visiting every tile")
            return
        size = first_size + second_size
        self.paths[first_end] = second_end, size
        self.paths[second_end] = first_end, size
        if size < len(self.possible) and second_end in self.possible[first_end]:
            # A two-tile path already uses the edge between its endpoints.
            if second_end not in self.joined[first_end]:
                self.disconnect(first_end, second_end, pending)

    def constrain(
        self, point: Point, neighbors: set[Point], pending: deque[Point]
    ) -> None:
        """Fix a tile's shape and queue its neighbors for propagation."""
        for neighbor in neighbors:
            self.connect(point, neighbor, pending)
        for neighbor in self.possible[point] - neighbors:
            self.disconnect(point, neighbor, pending)

    def deduce(self, pending: deque[Point]) -> None:
        """Apply the two-edge constraint until no new deductions remain."""
        while pending:
            point = pending.popleft()
            possible = self.possible[point]
            joined = self.joined[point]
            if len(possible) < 2:
                raise InvalidBoard("a trace tile has fewer than two possible edges")
            if len(joined) == 2:
                for neighbor in possible - joined:
                    self.disconnect(point, neighbor, pending)
            elif len(possible) == 2:
                for neighbor in possible - joined:
                    self.connect(point, neighbor, pending)

    def print_time(self) -> int:
        """Sum the position-weighted cost of every resolved trace."""
        return sum(
            PRINT_TIMES[frozenset((nx - x, ny - y) for nx, ny in neighbors)]
            * (1 + y + 1000 * x)
            for (x, y), neighbors in self.joined.items()
            if len(neighbors) == 2
        )


def build_board(data: Data, *, single_loop: bool) -> Board:
    """Build the allowed grid edges and propagate the undamaged traces."""
    tiles = {
        (x, y): tile
        for y, row in enumerate(data)
        for x, tile in enumerate(row)
        if tile != "#"
    }
    possible = {
        (x, y): {
            (x + dx, y + dy)
            for dx, dy in (UP, DOWN, LEFT, RIGHT)
            if (x + dx, y + dy) in tiles
        }
        for x, y in tiles
    }
    paths = {point: (point, 1) for point in tiles} if single_loop else None
    board = Board(possible, {point: set() for point in tiles}, paths)
    pending = deque(tiles)
    for (x, y), tile in tiles.items():
        if tile in TRACES:
            neighbors = {(x + dx, y + dy) for dx, dy in TRACES[tile]}
            board.constrain((x, y), neighbors, pending)
    board.deduce(pending)
    return board


def complete(board: Board) -> Board:
    """Try feasible shapes at the least ambiguous unresolved tile."""
    pending_boards = [board]
    while pending_boards:
        board = pending_boards.pop()
        choices = (
            (point, board.possible[point] - neighbors, 2 - len(neighbors))
            for point, neighbors in board.joined.items()
            if len(neighbors) < 2
        )
        choice = min(choices, key=lambda item: (len(item[1]), item[2]), default=None)
        if choice is None:
            return board

        point, available, needed = choice
        for extra in combinations(sorted(available), needed):
            candidate = board.copy()
            pending: deque[Point] = deque()
            try:
                candidate.constrain(point, board.joined[point].union(extra), pending)
                candidate.deduce(pending)
            except InvalidBoard:
                continue
            pending_boards.append(candidate)
    raise InvalidBoard("no single loop visits every trace tile")


class Puzzle(Solution[Data]):
    """Deduce the missing circuit-board traces."""

    def parse(self, text: str) -> Data:
        """Read the rectangular grid of obstructions and traces."""
        rows = tuple(text.splitlines())
        symbols = TRACES.keys() | {"#", "."}
        if (
            not rows
            or not rows[0]
            or any(len(row) != len(rows[0]) or set(row) - symbols for row in rows)
        ):
            raise ValueError("expected a rectangular circuit board")
        return rows

    def part1(self, data: Data) -> int:
        """Price the traces deduced from neighboring tiles."""
        return build_board(data, single_loop=False).print_time()

    def part2(self, data: Data) -> int:
        """Price a completed circuit that visits every trace tile once."""
        return complete(build_board(data, single_loop=True)).print_time()


solution = Puzzle(year=2026, day=9, title="Peaceful Parlor")
