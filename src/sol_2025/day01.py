"""2025 Day 1: Secret Entrance."""

from src.solution import Solution

type Data = list[tuple[str, int]]
DIAL_SIZE = 100


class Puzzle(Solution[Data]):
    """Track rotations of the circular safe dial."""

    def parse(self, text: str) -> Data:
        """Read left and right rotations with nonnegative distances."""
        rotations = []
        for number, line in enumerate(text.splitlines(), 1):
            if (
                len(line) < 2
                or line[0] not in "LR"
                or not line[1:].isascii()
                or not line[1:].isdecimal()
            ):
                raise ValueError(
                    f"line {number}: expected L or R followed by a distance"
                )
            rotations.append((line[0], int(line[1:])))
        return rotations

    def part1(self, data: Data) -> int:
        """Count rotations that finish at zero."""
        position = 50
        zeros = 0
        for direction, distance in data:
            position = (
                position + (distance if direction == "R" else -distance)
            ) % DIAL_SIZE
            zeros += position == 0
        return zeros

    def part2(self, data: Data) -> int:
        """Count every click on zero, including complete extra revolutions."""
        position = 50
        zeros = 0
        for direction, distance in data:
            # Starting at zero does not count as a click; a full turn is needed
            # before the first subsequent zero in either direction.
            first = (
                (DIAL_SIZE - position) if direction == "R" else position
            ) % DIAL_SIZE or DIAL_SIZE
            if first <= distance:
                zeros += 1 + (distance - first) // DIAL_SIZE
            position = (
                position + (distance if direction == "R" else -distance)
            ) % DIAL_SIZE
        return zeros


solution = Puzzle(year=2025, day=1, title="Secret Entrance")
