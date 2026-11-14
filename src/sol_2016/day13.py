"""2016 Day 13: A Maze of Twisty Little Cubicles."""

from collections import deque

from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[int]):
    def parse(self, text: str) -> int:
        try:
            favorite = int(text.strip())
        except ValueError as error:
            raise ValueError("expected a nonnegative favorite number") from error
        if favorite < 0:
            raise ValueError("expected a nonnegative favorite number")
        return favorite

    def distances(
        self,
        favorite: int,
        *,
        target: Coordinate | None = None,
        limit: int | None = None,
    ) -> dict[Coordinate, int]:
        """Search reachable open cells until the target or distance limit is met.

        An unbounded search for a target assumes it is reachable or its connected
        component is finite; an infinite component cannot prove unreachability.
        """
        distances = {(1, 1): 0}
        queue = deque([(1, 1)])
        while queue:
            x, y = queue.popleft()
            distance = distances[x, y]
            if (x, y) == target:
                return distances
            if limit is not None and distance >= limit:
                continue
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nx < 0 or ny < 0 or (nx, ny) in distances:
                    continue
                value = nx * nx + 3 * nx + 2 * nx * ny + ny + ny * ny + favorite
                if value.bit_count() % 2 == 0:
                    distances[nx, ny] = distance + 1
                    queue.append((nx, ny))
        return distances

    def part1(self, data: int) -> int:
        target = (31, 39)
        try:
            return self.distances(data, target=target)[target]
        except KeyError as error:
            raise ValueError("target is unreachable") from error

    def part2(self, data: int) -> int:
        return len(self.distances(data, limit=50))


solution = Puzzle(year=2016, day=13, title="A Maze of Twisty Little Cubicles")
