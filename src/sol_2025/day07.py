"""2025 Day 7: Laboratories."""

from collections import defaultdict

from src.solution import Solution

type Data = tuple[str, ...]


class Puzzle(Solution[Data]):
    """Follow classical beams and quantum timelines through the manifold."""

    def parse(self, text: str) -> Data:
        """Read a rectangular manifold with one source on its top row."""
        grid = tuple(text.splitlines())
        if (
            not grid
            or not grid[0]
            or any(
                len(row) != len(grid[0]) or set(row) - {".", "S", "^"} for row in grid
            )
            or sum(row.count("S") for row in grid) != 1
            or "S" not in grid[0]
        ):
            raise ValueError("expected a rectangular manifold with one top-row source")
        return grid

    def counts(self, data: Data) -> tuple[int, int]:
        """Count physical beam splits and the resulting quantum timelines.

        Beam counts at a column are combined, but each splitter is counted once
        per occupied column rather than once per incoming timeline.
        """
        beams = {data[0].index("S"): 1}
        splits = 0
        exited = 0
        for row in data[1:]:
            next_beams: dict[int, int] = defaultdict(int)
            for x, timelines in beams.items():
                if row[x] == "^":
                    splits += 1
                    for neighbor in (x - 1, x + 1):
                        if 0 <= neighbor < len(row):
                            next_beams[neighbor] += timelines
                        else:
                            exited += timelines
                else:
                    next_beams[x] += timelines
            beams = next_beams
        return splits, exited + sum(beams.values())

    def part1(self, data: Data) -> int:
        """Count beam-splitter encounters across the manifold."""
        return self.counts(data)[0]

    def part2(self, data: Data) -> int:
        """Count all resulting timelines, including those exiting the sides."""
        return self.counts(data)[1]


solution = Puzzle(year=2025, day=7, title="Laboratories")
