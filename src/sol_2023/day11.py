"""2023 Day 11: Cosmic Expansion."""

from __future__ import annotations

from src.solution import Solution

Point = tuple[int, int]


def parse_input(raw: str) -> list[str]:
    """Return galaxy grid."""
    return raw.strip().splitlines()


def expanded_positions(grid: list[str], scale: int) -> list[Point]:
    """Return galaxy coordinates after expansion."""
    galaxies: list[Point] = []
    empty_rows = [i for i, row in enumerate(grid) if "#" not in row]
    empty_cols = [c for c in range(len(grid[0])) if all(row[c] == "." for row in grid)]
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "#":
                added_r = sum(1 for er in empty_rows if er < r) * (scale - 1)
                added_c = sum(1 for ec in empty_cols if ec < c) * (scale - 1)
                galaxies.append((r + added_r, c + added_c))
    return galaxies


def total_distances(galaxies: list[Point]) -> int:
    """Sum of Manhattan distances between all galaxy pairs."""
    total = 0
    for i, (r1, c1) in enumerate(galaxies):
        for r2, c2 in galaxies[i + 1 :]:
            total += abs(r1 - r2) + abs(c1 - c2)
    return total


def solve_part_one(grid: list[str]) -> int:
    """Total distances with expansion factor 2."""
    galaxies = expanded_positions(grid, 2)
    return total_distances(galaxies)


def solve_part_two(grid: list[str]) -> int:
    """Total distances with expansion factor 1,000,000."""
    galaxies = expanded_positions(grid, 1_000_000)
    return total_distances(galaxies)


type Data = list[str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=11, title="Cosmic Expansion")
