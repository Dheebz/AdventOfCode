"""2019 Day 15: Oxygen System."""

from collections import deque

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution

type Coordinate = tuple[int, int]
MOVES = {1: (0, -1), 2: (0, 1), 3: (-1, 0), 4: (1, 0)}
REVERSE = {1: 2, 2: 1, 3: 4, 4: 3}


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def explore(self, data: list[int]) -> tuple[set[Coordinate], Coordinate]:
        """Map reachable floor using one droid that backtracks at each branch."""
        computer = Computer(data)
        accessible = {(0, 0)}
        seen = {(0, 0)}
        oxygen = None
        # Each frame holds a position, untried moves, and the move used to enter it.
        stack = [((0, 0), iter(MOVES), None)]
        while stack:
            position, moves, entry = stack[-1]
            direction = next(moves, None)
            if direction is None:
                stack.pop()
                if entry is not None:
                    computer.inputs.append(REVERSE[entry])
                    if computer.run() not in (1, 2):
                        raise ValueError("droid could not backtrack")
                continue
            dx, dy = MOVES[direction]
            neighbor = (position[0] + dx, position[1] + dy)
            if neighbor in seen:
                continue
            seen.add(neighbor)
            computer.inputs.append(direction)
            status = computer.run()
            if status == 0:
                continue
            if status not in (1, 2):
                raise ValueError("invalid droid movement response")
            accessible.add(neighbor)
            if status == 2:
                oxygen = neighbor
            stack.append((neighbor, iter(MOVES), direction))
        if oxygen is None:
            raise ValueError("oxygen system not found")
        return accessible, oxygen

    def distances(
        self, floor: set[Coordinate], start: Coordinate
    ) -> dict[Coordinate, int]:
        """Compute shortest walking distances across the discovered floor."""
        queue = deque([start])
        distances = {start: 0}
        while queue:
            x, y = queue.popleft()
            for dx, dy in MOVES.values():
                neighbor = (x + dx, y + dy)
                if neighbor in floor and neighbor not in distances:
                    distances[neighbor] = distances[x, y] + 1
                    queue.append(neighbor)
        return distances

    def part1(self, data: list[int]) -> int:
        floor, oxygen = self.explore(data)
        return self.distances(floor, (0, 0))[oxygen]

    def part2(self, data: list[int]) -> int:
        floor, oxygen = self.explore(data)
        return max(self.distances(floor, oxygen).values())


solution = Puzzle(year=2019, day=15, title="Oxygen System")
