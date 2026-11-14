"""Grove Positioning System -- Advent of Code 2022 Day 20."""

from __future__ import annotations

from src.solution import Solution


def mix(values: list[int], rounds: int = 1) -> list[int]:
    """Mix numbers according to puzzle rules."""
    items: list[tuple[int, int]] = list(enumerate(values))
    mixed = items.copy()
    length = len(values)
    for _ in range(rounds):
        for item in items:
            idx = mixed.index(item)
            mixed.pop(idx)
            shift = item[1]
            new_idx = (idx + shift) % (length - 1)
            mixed.insert(new_idx, item)
    return [val for _, val in mixed]


def grove_coordinates(values: list[int]) -> int:
    """Sum of values 1000/2000/3000 after zero."""
    zero_idx = values.index(0)
    length = len(values)
    return sum(values[(zero_idx + offset) % length] for offset in (1000, 2000, 3000))


type Data = list[int]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[int]:
        """Return list of numbers to mix."""
        return [int(line) for line in text.strip().splitlines() if line]

    def part1(self, values: list[int]) -> int:
        """Decrypt after single mix."""
        mixed = mix(values)
        return grove_coordinates(mixed)

    def part2(self, values: list[int]) -> int:
        """Decrypt with decryption key and multiple rounds."""
        key = 811_589_153
        scaled = [v * key for v in values]
        mixed = mix(scaled, rounds=10)
        return grove_coordinates(mixed)


solution = Puzzle(year=2022, day=20, title="Grove Positioning System")
