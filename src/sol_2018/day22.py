"""2018 Day 22: Mode Maze."""

import heapq
import re

from src.solution import Solution

type Data = tuple[int, tuple[int, int]]
type Coordinate = tuple[int, int]


class Cave:
    """Lazily compute and cache cave erosion levels for one depth and target."""

    def __init__(self, depth: int, target: Coordinate) -> None:
        """Set the cave parameters and initialize the erosion cache."""
        self.depth = depth
        self.target = target
        self.cache: dict[Coordinate, int] = {}

    def erosion(self, x: int, y: int) -> int:
        """Return the erosion level, filling prerequisite cells iteratively.

        Interior cells depend on their left and upper neighbors. The explicit
        stack avoids recursion depth limits when the search explores far away.
        """
        pending = [(x, y)]
        while pending:
            a, b = pending[-1]
            if (a, b) in self.cache:
                pending.pop()
                continue
            if (a, b) in {(0, 0), self.target}:
                geological = 0
            elif b == 0:
                geological = a * 16807
            elif a == 0:
                geological = b * 48271
            else:
                left, above = (a - 1, b), (a, b - 1)
                if left not in self.cache:
                    pending.append(left)
                    continue
                if above not in self.cache:
                    pending.append(above)
                    continue
                geological = self.cache[left] * self.cache[above]
            self.cache[a, b] = (geological + self.depth) % 20183
            pending.pop()
        return self.cache[x, y]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        match = re.fullmatch(r"depth: (\d+)\s+target: (\d+),(\d+)\s*", text)
        if not match:
            raise ValueError("expected cave depth and target coordinates")
        return int(match[1]), (int(match[2]), int(match[3]))

    def part1(self, data: Data) -> int:
        depth, (tx, ty) = data
        cave = Cave(depth, (tx, ty))
        return sum(cave.erosion(x, y) % 3 for x in range(tx + 1) for y in range(ty + 1))

    def part2(self, data: Data) -> int:
        depth, target = data
        cave = Cave(depth, target)
        # Tools 0, 1, 2 respectively correspond to neither, torch, climbing.
        allowed = ({1, 2}, {0, 2}, {0, 1})
        if (
            1 not in allowed[cave.erosion(0, 0) % 3]
            or 1 not in allowed[cave.erosion(*target) % 3]
        ):
            raise ValueError("torch is not valid at the start or target")

        def estimate(x: int, y: int, tool: int) -> int:
            # Manhattan distance is a movement lower bound; the torch switch is
            # unavoidable when arriving without the required tool equipped.
            return abs(x - target[0]) + abs(y - target[1]) + (0 if tool == 1 else 7)

        queue = [(estimate(0, 0, 1), 0, 0, 0, 1)]
        best = {(0, 0, 1): 0}
        while queue:
            _, time, x, y, tool = heapq.heappop(queue)
            if time != best[x, y, tool]:
                continue
            if (x, y) == target and tool == 1:
                return time
            moves = [
                (x, y, other, 7)
                for other in allowed[cave.erosion(x, y) % 3]
                if other != tool
            ]
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nx >= 0 and ny >= 0 and tool in allowed[cave.erosion(nx, ny) % 3]:
                    moves.append((nx, ny, tool, 1))
            for nx, ny, next_tool, cost in moves:
                state = (nx, ny, next_tool)
                next_time = time + cost
                if next_time < best.get(state, 10**20):
                    best[state] = next_time
                    heapq.heappush(
                        queue,
                        (
                            next_time + estimate(nx, ny, next_tool),
                            next_time,
                            nx,
                            ny,
                            next_tool,
                        ),
                    )
        raise ValueError("target unreachable")


solution = Puzzle(year=2018, day=22, title="Mode Maze")
