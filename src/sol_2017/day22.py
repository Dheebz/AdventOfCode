"""2017 Day 22: Sporifica Virus."""

from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[set[Coordinate]]):
    def parse(self, text: str) -> set[Coordinate]:
        lines = text.splitlines()
        if (
            not lines
            or len(lines) % 2 == 0
            or any(len(line) != len(lines) or set(line) - {".", "#"} for line in lines)
        ):
            raise ValueError("expected an odd square grid")
        center = len(lines) // 2
        return {
            (x - center, y - center)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        }

    def bursts(self, data: set[Coordinate], count: int, *, evolved: bool) -> int:
        """Simulate bursts, storing only non-clean states on the unbounded grid."""
        # 0, 1, 2, 3 represent clean, weakened, infected and flagged; an
        # absent dictionary entry is clean and can be removed after a transition.
        nodes = {position: 2 for position in data}
        directions = ((0, -1), (1, 0), (0, 1), (-1, 0))
        x = y = direction = infections = 0
        for _ in range(count):
            state = nodes.get((x, y), 0)
            if evolved:
                direction = (direction + (-1, 0, 1, 2)[state]) % 4
                next_state = (state + 1) % 4
            else:
                direction = (direction + (1 if state else -1)) % 4
                next_state = 0 if state else 2
            if next_state:
                nodes[x, y] = next_state
            else:
                nodes.pop((x, y), None)
            infections += next_state == 2
            dx, dy = directions[direction]
            x += dx
            y += dy
        return infections

    def part1(self, data: set[Coordinate]) -> int:
        return self.bursts(data, 10000, evolved=False)

    def part2(self, data: set[Coordinate]) -> int:
        return self.bursts(data, 10000000, evolved=True)


solution = Puzzle(year=2017, day=22, title="Sporifica Virus")
