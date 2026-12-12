"""2026 Day 1: Dusty Shed."""

import math
from collections import Counter
from collections.abc import Iterable

from src.solution import Solution

type Data = Iterable[int]


class Puzzle(Solution[Data]):
    """Multiply the most or least frequently occurring values."""

    def parse(self, text: str) -> Data:
        """Parse the shed inventory into integer values.

        Args:
            text: Multi-line input with one integer per line.

        Returns:
            An iterable of inventory values.
        """
        yield from (int(line) for line in text.splitlines())

    def part1(self, data: Data, size: int = 3) -> int:
        """Compute the product of the most frequent values.

        Args:
            data: Inventory values returned by `parse`.
            size: Number of distinct values to select, defaulting to three.

        Returns:
            Product of the selected values.
        """
        keys = [val for val, _ in Counter(data).most_common(size)]
        return math.prod(keys)

    def part2(self, data: Data, size: int = 3) -> int:
        """Compute the product of the least frequent values.

        Args:
            data: Inventory values returned by `parse`.
            size: Number of distinct values to select, defaulting to three.

        Returns:
            Product of the selected values.
        """
        if size <= 0:
            return 1
        keys = [val for val, _ in Counter(data).most_common()[-size:]]
        return math.prod(keys)


solution = Puzzle(
    year=2026,
    day=1,
    title="Dusty Shed",
)
