"""2025 Day 2: Gift Shop."""

from src.solution import Solution

type Data = list[tuple[int, int]]


class Puzzle(Solution[Data]):
    """Identify repeated-digit product IDs in inclusive ranges."""

    def parse(self, text: str) -> Data:
        """Parse ordered, nonnegative inclusive ID ranges."""
        ranges = []
        for piece in text.strip().split(","):
            try:
                a, b = map(int, piece.split("-"))
                if not 0 <= a <= b:
                    raise ValueError
            except ValueError as error:
                raise ValueError("expected ordered nonnegative ID ranges") from error
            ranges.append((a, b))
        return ranges

    def doubled(self, value: int) -> bool:
        """Check whether the decimal ID consists of two identical halves."""
        text = str(value)
        return len(text) % 2 == 0 and text[: len(text) // 2] == text[len(text) // 2 :]

    def repeated(self, value: int) -> bool:
        """Check whether the decimal ID is built from a shorter repeated block."""
        text = str(value)
        # A nontrivial rotation matches the original exactly when it is periodic.
        return text in (text + text)[1:-1]

    def part1(self, data: Data) -> int:
        """Sum IDs made from two copies of the same digit sequence."""
        return sum(
            value
            for start, end in data
            for value in range(start, end + 1)
            if self.doubled(value)
        )

    def part2(self, data: Data) -> int:
        """Sum IDs made from any repeated digit sequence."""
        return sum(
            value
            for start, end in data
            for value in range(start, end + 1)
            if self.repeated(value)
        )


solution = Puzzle(year=2025, day=2, title="Gift Shop")
