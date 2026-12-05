"""2026 Day 2: Fulminating Farmland."""

from collections import Counter

from src.solution import Solution

WAYPOINTS = "roygbv"


class Puzzle(Solution[str]):
    """Calculate the robot's travel along the repeating colour sequence."""

    def parse(self, text: str) -> str:
        """Parse and validate the program of waypoint colours."""
        program = text.strip()
        if not program or set(program) - set(WAYPOINTS):
            raise ValueError("expected a program of waypoint colours")
        return program

    def part1(self, data: str) -> int:
        """Follow the program from red and return the distance travelled."""
        position = 0
        distance = 0
        for colour in data:
            target = WAYPOINTS.index(colour)
            # Repeating the current colour requires a full cycle, not zero steps.
            distance += (target - position) % len(WAYPOINTS) or len(WAYPOINTS)
            position = target
        return distance

    def part2(self, data: str) -> int:
        """Maximize travel by rearranging the existing instructions.

        Each move loses its backwards gap from the maximum of six steps.
        Grouping equal colours and visiting groups backwards from red minimizes
        the sum of those gaps, even when some colours are absent.
        """
        counts = Counter(data)
        program = "".join(colour * counts[colour] for colour in "rvbgyo")
        return self.part1(program)


solution = Puzzle(year=2026, day=2, title="Fulminating Farmland")
