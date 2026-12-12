"""2026 Day 10: Icy Expanse."""

from collections import deque
from collections.abc import Iterable
from dataclasses import dataclass
from heapq import heappop, heappush
from math import prod

from src.solution import Solution

DIRECTIONS = ((0, -1), (-1, 0), (1, 0), (0, 1))


@dataclass(frozen=True)
class Region:
    """Walkable tiles, robot positions, and shelters in one region."""

    moves: dict[int, tuple[int, ...]]
    robots: tuple[int, ...]
    shelters: tuple[int, ...]

    def distances(self, sources: Iterable[int]) -> dict[int, int]:
        """Find a shortest walking distance from the nearest source."""
        queue = deque(sources)
        distances = dict.fromkeys(queue, 0)
        while queue:
            position = queue.popleft()
            for neighbor in self.moves[position]:
                if neighbor not in distances:
                    distances[neighbor] = distances[position] + 1
                    queue.append(neighbor)
        return distances

    def broadcast(self, robots: tuple[int, ...], direction: int) -> tuple[int, ...]:
        """Move robots together, allowing them to follow into vacated tiles."""
        destinations = tuple(self.moves[robot][direction] for robot in robots)
        if len(set(destinations)) == len(robots):
            return tuple(sorted(destinations))

        # Work from front to back so a stopped robot also stops its followers.
        occupied: set[int] = set()
        front_first = robots if direction < 2 else reversed(robots)
        for robot in front_first:
            destination = self.moves[robot][direction]
            occupied.add(robot if destination in occupied else destination)
        return tuple(sorted(occupied))


type Data = tuple[Region, ...]


def individual_moves(region: Region) -> int:
    """Match robots to distinct shelters at minimum total walking distance."""
    costs = {0: 0}
    for robot in region.robots:
        distances = region.distances((robot,))
        next_costs: dict[int, int] = {}
        for index, shelter in enumerate(region.shelters):
            if shelter not in distances:
                continue
            bit = 1 << index
            for occupied, cost in costs.items():
                if occupied & bit:
                    continue
                total = cost + distances[shelter]
                assignment = occupied | bit
                if assignment not in next_costs or total < next_costs[assignment]:
                    next_costs[assignment] = total
        costs = next_costs

    if not costs:
        raise ValueError("the robots cannot all reach distinct shelters")
    # Along the matched paths, a robot can always move toward a vacancy.
    return min(costs.values())


def broadcast_moves(region: Region) -> int:
    """Find the shortest sequence of shared commands with A* search."""
    distances = region.distances(region.shelters)
    if any(robot not in distances for robot in region.robots):
        raise ValueError("a robot cannot reach any shelter")

    def remaining(robots: tuple[int, ...]) -> int:
        return max((distances[robot] for robot in robots), default=0)

    estimate = remaining(region.robots)
    queue = [(estimate, estimate, region.robots)]
    best = {region.robots: 0}
    while queue:
        total, estimate, robots = heappop(queue)
        steps = total - estimate
        if steps != best[robots]:
            continue
        if estimate == 0:
            return steps
        for direction in range(len(DIRECTIONS)):
            neighbor = region.broadcast(robots, direction)
            next_steps = steps + 1
            if neighbor not in best or next_steps < best[neighbor]:
                best[neighbor] = next_steps
                estimate = remaining(neighbor)
                heappush(queue, (next_steps + estimate, estimate, neighbor))
    raise ValueError("no shared command sequence puts every robot in a shelter")


class Puzzle(Solution[Data]):
    """Get each isolated group of robots to shelter."""

    def parse(self, text: str) -> Data:
        """Read each region and precompute the moves from its walkable tiles."""
        regions: list[Region] = []
        for block in text.strip().replace("\r\n", "\n").split("\n\n"):
            rows = block.splitlines()
            if (
                not rows
                or not rows[0]
                or any(
                    len(row) != len(rows[0]) or set(row) - {"#", ".", "@", "S"}
                    for row in rows
                )
            ):
                raise ValueError("expected rectangular regions of paths and crystals")
            width = len(rows[0])
            tiles = {
                (x, y): tile
                for y, row in enumerate(rows)
                for x, tile in enumerate(row)
                if tile != "#"
            }
            moves = {
                y * width + x: tuple(
                    (y + dy) * width + x + dx
                    if (x + dx, y + dy) in tiles
                    else y * width + x
                    for dx, dy in DIRECTIONS
                )
                for x, y in tiles
            }
            robots = tuple(
                y * width + x for (x, y), tile in tiles.items() if tile == "@"
            )
            shelters = tuple(
                y * width + x for (x, y), tile in tiles.items() if tile == "S"
            )
            regions.append(Region(moves, robots, shelters))
        return tuple(regions)

    def part1(self, data: Data) -> int:
        """Multiply the minimum move counts for individual instructions."""
        return prod(individual_moves(region) for region in data)

    def part2(self, data: Data) -> int:
        """Multiply the minimum move counts for broadcast instructions."""
        return prod(broadcast_moves(region) for region in data)


solution = Puzzle(year=2026, day=10, title="Icy Expanse")
