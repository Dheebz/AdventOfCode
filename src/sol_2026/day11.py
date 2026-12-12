"""2026 Day 11: Sprawling Warehouse."""

from collections.abc import Iterator
from dataclasses import dataclass

from src.solution import Solution

PI = 2026

type Interval = tuple[int, int]


@dataclass(frozen=True)
class Instruction:
    """Add an offset or reflect the accumulator across an offset."""

    offset: int
    reflect: bool
    comparison: str = ""
    threshold: int = 0

    def apply(self, value: int) -> int:
        """Execute the instruction when its comparison passes."""
        if self.comparison == "<" and value >= self.threshold:
            return value
        if self.comparison == ">" and value <= self.threshold:
            return value
        return self.offset - value if self.reflect else value + self.offset

    def preimages(self, interval: Interval) -> Iterator[Interval]:
        """Yield the inclusive input ranges that map into this output range."""
        low, high = interval
        if self.reflect:
            start, end = self.offset - high, self.offset - low
        else:
            start, end = low - self.offset, high - self.offset

        if self.comparison == "<":
            end = min(end, self.threshold - 1)
            low = max(low, self.threshold)
        elif self.comparison == ">":
            start = max(start, self.threshold + 1)
            high = min(high, self.threshold)
        if start <= end:
            yield start, end
        if self.comparison and low <= high:
            yield low, high


type Data = tuple[Instruction, ...]


def merge_intervals(intervals: list[Interval]) -> list[Interval]:
    """Coalesce neighboring or overlapping inclusive ranges."""
    merged: list[Interval] = []
    for low, high in sorted(intervals):
        if merged and low <= merged[-1][1] + 1:
            start, end = merged[-1]
            merged[-1] = start, max(end, high)
        else:
            merged.append((low, high))
    return merged


class Puzzle(Solution[Data]):
    """Run the warehouse program forwards or find its possible inputs."""

    def parse(self, text: str) -> Data:
        """Read arithmetic operations and their optional comparisons."""
        instructions: list[Instruction] = []
        for line in text.splitlines():
            operation, separator, condition = line.partition(" if ")
            match operation.split():
                case ["acc", "=", "acc", "+", amount]:
                    reflect = False
                case ["acc", "=", amount, "-", "acc"]:
                    reflect = True
                case _:
                    raise ValueError(f"invalid accumulator instruction: {line!r}")
            match condition.split():
                case [] if not separator:
                    instructions.append(Instruction(int(amount), reflect))
                case ["acc", "<" | ">" as comparison, threshold]:
                    instructions.append(
                        Instruction(int(amount), reflect, comparison, int(threshold))
                    )
                case _:
                    raise ValueError(f"invalid accumulator condition: {line!r}")
        return tuple(instructions)

    def part1(self, data: Data) -> int:
        """Find the storage location for item 2026."""
        accumulator = PI
        for instruction in data:
            accumulator = instruction.apply(accumulator)
        return accumulator

    def part2(self, data: Data) -> int:
        """Count the item numbers that map to storage location 2026."""
        intervals = [(PI, PI)]
        for instruction in reversed(data):
            intervals = merge_intervals(
                [
                    source
                    for interval in intervals
                    for source in instruction.preimages(interval)
                ]
            )
        return sum(high - low + 1 for low, high in intervals)


solution = Puzzle(year=2026, day=11, title="Sprawling Warehouse")
