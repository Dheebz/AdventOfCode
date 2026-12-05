"""2026 Day 4: find short repeating patterns in damaged barcodes."""

from src.solution import Solution

type Data = list[str]


def shortest_pattern(barcode: str) -> int:
    """Return the shortest repeating pattern compatible with a barcode.

    Positions with the same remainder modulo the pattern length must have
    the same color. Unknown positions impose no constraint, and the last
    repetition does not need to be complete.
    """
    for length in range(1, len(barcode) + 1):
        colors = [""] * length
        for index, color in enumerate(barcode):
            if color == "?":
                continue
            position = index % length
            if colors[position] and colors[position] != color:
                break
            colors[position] = color
        else:
            return length
    raise ValueError("barcode must not be empty")


class Puzzle(Solution[Data]):
    """Calculate printing instructions for individual and joined barcodes."""

    def parse(self, text: str) -> Data:
        """Read nonempty barcodes, rejecting unknown color symbols."""
        barcodes = text.splitlines()
        if not barcodes or any(
            not line or set(line) - set("roygbv?") for line in barcodes
        ):
            raise ValueError(
                "expected nonempty barcodes containing r, o, y, g, b, v or ?"
            )
        return barcodes

    def part1(self, data: Data) -> int:
        """Sum the minimum instruction counts for separate barcodes."""
        return sum(shortest_pattern(barcode) for barcode in data)

    def part2(self, data: Data) -> int:
        """Find the minimum instruction count for the joined barcode."""
        return shortest_pattern("".join(data))


solution = Puzzle(year=2026, day=4, title="Perilous Pier")
