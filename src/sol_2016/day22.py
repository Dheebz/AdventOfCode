"""2016 Day 22: Grid Computing."""

import re
from collections import deque
from dataclasses import dataclass

from src.solution import Solution

LINE = re.compile(r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T\s+\d+%")
type Coordinate = tuple[int, int]


@dataclass(frozen=True)
class Node:
    """Storage capacity, occupied space, and free space of a grid node."""

    size: int
    used: int
    available: int


type Data = dict[Coordinate, Node]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        nodes = {}
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith(("root@", "Filesystem")):
                continue
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid node")
            x, y, size, used, available = map(int, match.groups())
            if (x, y) in nodes or used + available != size:
                raise ValueError(f"line {number}: inconsistent or duplicate node")
            nodes[x, y] = Node(size, used, available)
        if not nodes:
            raise ValueError("no nodes")
        return nodes

    def part1(self, data: Data) -> int:
        return sum(
            a != b and node.used > 0 and node.used <= other.available
            for a, node in data.items()
            for b, other in data.items()
        )

    def part2(self, data: Data) -> int:
        empty_nodes = [position for position, node in data.items() if node.used == 0]
        if len(empty_nodes) != 1:
            raise ValueError("expected exactly one empty node")
        empty = empty_nodes[0]
        movable = {
            position for position, node in data.items() if node.used <= data[empty].size
        }
        walls = set(data) - movable
        used = [data[p].used for p in movable if data[p].used]
        # The two checks below establish that every movable payload fits in
        # every movable node, but two payloads cannot coexist in one node.
        # Therefore the search can track only the empty and goal positions.
        if (
            not used
            or max(used) > min(data[p].size for p in movable)
            or 2 * min(used) <= max(data[p].size for p in movable)
        ):
            raise ValueError("grid cannot be reduced to empty-node movements")
        # Walls must neither send data into the movable area nor accept it.
        if walls and (
            min(data[p].used for p in walls) <= max(data[p].size for p in movable)
            or max(data[p].available for p in walls) >= min(used)
        ):
            raise ValueError("wall nodes may participate in a transfer")
        goal = (max(x for x, y in data if y == 0), 0)
        if goal not in movable or (0, 0) not in movable:
            raise ValueError("goal or destination is blocked")
        queue = deque([(empty, goal, 0)])
        seen = {(empty, goal)}
        while queue:
            (x, y), goal, steps = queue.popleft()
            if goal == (0, 0):
                return steps
            for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                next_goal = (x, y) if neighbor == goal else goal
                state = (neighbor, next_goal)
                if neighbor in movable and state not in seen:
                    seen.add(state)
                    queue.append((neighbor, next_goal, steps + 1))
        raise ValueError("goal data cannot reach the origin")


solution = Puzzle(year=2016, day=22, title="Grid Computing")
