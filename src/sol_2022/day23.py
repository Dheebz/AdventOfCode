"""Unstable Diffusion -- Advent of Code 2022 Day 23."""

from __future__ import annotations

from collections import Counter

from src.solution import Solution

Point = tuple[int, int]


DIRECTIONS = [
    ("N", [(0, -1), (-1, -1), (1, -1)]),
    ("S", [(0, 1), (-1, 1), (1, 1)]),
    ("W", [(-1, 0), (-1, -1), (-1, 1)]),
    ("E", [(1, 0), (1, -1), (1, 1)]),
]


def simulate_round(elves: set[Point], start_dir: int) -> tuple[set[Point], bool]:
    """Execute one round of movement proposals and apply them.

    Args:
        elves: Current elf positions.
        start_dir: Index of the direction to try first.

    Returns:
        Tuple containing the new elf positions and a flag indicating movement.
    """
    proposals: dict[Point, Point] = {}
    counts: Counter[Point] = Counter()
    moved = False

    for x, y in elves:
        # Check neighbors
        if all(
            (x + dx, y + dy) not in elves
            for dx in (-1, 0, 1)
            for dy in (-1, 0, 1)
            if dx or dy
        ):
            proposals[(x, y)] = (x, y)
            counts[(x, y)] += 1
            continue
        for i in range(4):
            _, deltas = DIRECTIONS[(start_dir + i) % 4]
            if all((x + dx, y + dy) not in elves for dx, dy in deltas):
                dx, dy = deltas[0]
                target = (x + dx, y + dy)
                proposals[(x, y)] = target
                counts[target] += 1
                break
        else:
            proposals[(x, y)] = (x, y)
            counts[(x, y)] += 1

    new_elves = set()
    for pos, target in proposals.items():
        if counts[target] == 1:
            new_elves.add(target)
            if target != pos:
                moved = True
        else:
            new_elves.add(pos)
    return new_elves, moved


def bounding_area(elves: set[Point]) -> int:
    """Count empty tiles within the elves' bounding rectangle.

    Args:
        elves: Elf coordinates to bound.

    Returns:
        Number of empty tiles inside the bounding rectangle.
    """
    min_x = min(x for x, _ in elves)
    max_x = max(x for x, _ in elves)
    min_y = min(y for _, y in elves)
    max_y = max(y for _, y in elves)
    area = (max_x - min_x + 1) * (max_y - min_y + 1)
    return area - len(elves)


type Data = set[Point]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> set[Point]:
        """Parse the grid into elf positions.

        Args:
            text: Multiline grid where ``#`` marks an elf.

        Returns:
            Set of coordinates containing elves.
        """
        elves = set()
        for y, line in enumerate(text.strip().splitlines()):
            for x, ch in enumerate(line.strip()):
                if ch == "#":
                    elves.add((x, y))
        return elves

    def part1(self, elves: set[Point]) -> int:
        """Simulate 10 rounds and count the empty ground left.

        Args:
            elves: Starting elf positions.

        Returns:
            Number of empty tiles inside the bounding rectangle after 10 rounds.
        """
        elves = set(elves)
        start_dir = 0
        for _ in range(10):
            elves, _ = simulate_round(elves, start_dir)
            start_dir = (start_dir + 1) % 4
        return bounding_area(elves)

    def part2(self, elves: set[Point]) -> int:
        """Determine when the elves stop moving entirely.

        Args:
            elves: Starting elf positions.

        Returns:
            Round number when no elf changes position.
        """
        elves = set(elves)
        start_dir = 0
        rounds = 0
        while True:
            elves, moved = simulate_round(elves, start_dir)
            rounds += 1
            if not moved:
                return rounds
            start_dir = (start_dir + 1) % 4


solution = Puzzle(year=2022, day=23, title="Unstable Diffusion")
