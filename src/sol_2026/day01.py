"""Fill in the title and puzzle methods; run with mise run solution YEAR DAY."""

import math
from collections import Counter
from collections.abc import Iterable

from src.solution import Solution

# Change the item type to fit the puzzle: int, a dataclass, etc.
type Data = Iterable[int]


class Puzzle(Solution[Data]):
    """Implement the parser and both puzzle parts in the generated day."""

    def parse(self, text: str) -> Data:
        """Yield one item per input line. Convert or validate each item here."""
        yield from (int(line) for line in text.splitlines())

    def part1(self, data: Data, size: int = 3) -> int:
        keys = [val for val, _ in Counter(data).most_common(size)]
        return math.prod(keys)

    def part2(self, data: Data, size: int = 3) -> int:
        """Solve part two and return its answer."""
        keys = [val for val, _ in Counter(data).most_common()[-size:]]
        print(keys)
        return math.prod(keys)


solution = Puzzle(
    year=2026,
    day=1,
    title="Dusty Shed",
)
