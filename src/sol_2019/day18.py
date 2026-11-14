"""2019 Day 18: Many-Worlds Interpretation."""

import heapq
from collections import deque
from functools import cache

from src.solution import Solution

type Coordinate = tuple[int, int]
type Data = dict[Coordinate, str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(len(line) != len(lines[0]) for line in lines)
        ):
            raise ValueError("expected a rectangular key maze")
        maze = {}
        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                if char != "#":
                    if char not in ".@" and not (char.isascii() and char.isalpha()):
                        raise ValueError("invalid maze character")
                    maze[x, y] = char
        keys = [char for char in maze.values() if char.islower()]
        if not keys or len(keys) != len(set(keys)):
            raise ValueError("expected unique keys")
        return maze

    def shortest(self, data: Data, *, robots: bool) -> int:
        """Find the fewest steps needed to collect all keys.

        Args:
            data: Walkable coordinates mapped to their maze characters.
            robots: Split a single entrance into four, or use four existing
                entrances, when searching with multiple robots.

        Returns:
            Minimum combined distance traveled by the robots.

        Raises:
            ValueError: If the entrances are invalid or keys are unreachable.
        """
        maze = data.copy()
        starts = [position for position, char in maze.items() if char == "@"]
        if robots and len(starts) == 1:
            x, y = starts[0]
            for position in ((x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                maze.pop(position, None)
            starts = [(x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1)]
            if any(position not in maze for position in starts):
                raise ValueError("cannot split entrance into four robots")
            for position in starts:
                maze[position] = "@"
        if len(starts) != (4 if robots else 1):
            raise ValueError("unexpected number of entrances")
        all_keys = 0
        for char in maze.values():
            if char.islower():
                all_keys |= 1 << (ord(char) - ord("a"))

        # Reachability depends on the collected-key bitmask, not the route
        # used to reach this robot position; cache it across search states.
        @cache
        def reachable(
            start: Coordinate, keys: int
        ) -> tuple[tuple[Coordinate, int, int], ...]:
            queue = deque([(start, 0)])
            seen = {start}
            found = []
            while queue:
                (x, y), distance = queue.popleft()
                for neighbor in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)):
                    if neighbor in seen or neighbor not in maze:
                        continue
                    char = maze[neighbor]
                    if char.isupper() and not keys & (
                        1 << (ord(char.lower()) - ord("a"))
                    ):
                        continue
                    seen.add(neighbor)
                    if char.islower():
                        bit = 1 << (ord(char) - ord("a"))
                        if not keys & bit:
                            # Picking up a new key changes which doors can be
                            # crossed, so explore beyond it in a new state.
                            found.append((neighbor, bit, distance + 1))
                            continue
                    queue.append((neighbor, distance + 1))
            return tuple(found)

        # Dijkstra's state combines all robot positions with their shared keys.
        initial = (tuple(starts), 0)
        queue = [(0, *initial)]
        best = {initial: 0}
        while queue:
            distance, positions, keys = heapq.heappop(queue)
            if distance != best[positions, keys]:
                continue
            if keys == all_keys:
                return distance
            for i, position in enumerate(positions):
                for target, bit, steps in reachable(position, keys):
                    next_positions = (*positions[:i], target, *positions[i + 1 :])
                    state = (next_positions, keys | bit)
                    total = distance + steps
                    if total < best.get(state, 10**20):
                        best[state] = total
                        heapq.heappush(queue, (total, *state))
        raise ValueError("not all keys are reachable")

    def part1(self, data: Data) -> int:
        return self.shortest(data, robots=False)

    def part2(self, data: Data) -> int:
        return self.shortest(data, robots=True)


solution = Puzzle(year=2019, day=18, title="Many-Worlds Interpretation")
