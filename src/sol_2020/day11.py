"""2020 Day 11: Seating System."""

from src.solution import Solution

type Coordinate = tuple[int, int]
type Data = tuple[set[Coordinate], set[Coordinate], int, int]
DIRECTIONS = tuple((dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0]) or set(line) - {"L", "#", "."}
                for line in lines
            )
        ):
            raise ValueError("expected a rectangular seating map")
        seats = {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char != "."
        }
        occupied = {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        }
        return seats, occupied, len(lines[0]), len(lines)

    def stabilize(self, data: Data, *, visible: bool) -> int:
        """Evolve occupied seats until an iteration leaves the layout unchanged."""
        seats, initial, width, height = data
        # Seat locations never move, so both adjacent and visible-neighbor
        # relationships can be computed once before the simulation.
        neighbors = {}
        for x, y in seats:
            nearby = []
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy
                while 0 <= nx < width and 0 <= ny < height:
                    if (nx, ny) in seats:
                        nearby.append((nx, ny))
                        break
                    if not visible:
                        break
                    nx, ny = nx + dx, ny + dy
            neighbors[x, y] = nearby
        occupied = initial.copy()
        threshold = 5 if visible else 4
        while True:
            next_occupied = {
                seat
                for seat in seats
                if (
                    seat not in occupied
                    and not any(p in occupied for p in neighbors[seat])
                )
                or (
                    seat in occupied
                    and sum(p in occupied for p in neighbors[seat]) < threshold
                )
            }
            if next_occupied == occupied:
                return len(occupied)
            occupied = next_occupied

    def part1(self, data: Data) -> int:
        return self.stabilize(data, visible=False)

    def part2(self, data: Data) -> int:
        return self.stabilize(data, visible=True)


solution = Puzzle(year=2020, day=11, title="Seating System")
