"""2025 Day 8: Playground."""

from itertools import combinations
from math import prod

from src.solution import Solution

type Point = tuple[int, int, int]


class Puzzle(Solution[list[Point]]):
    """Connect junction boxes into circuits in increasing distance order."""

    def parse(self, text: str) -> list[Point]:
        """Read distinct three-dimensional junction-box coordinates."""
        points = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                x, y, z = map(int, line.split(","))
            except ValueError as error:
                raise ValueError(
                    f"line {number}: expected three coordinates"
                ) from error
            if (x, y, z) in points:
                raise ValueError(f"line {number}: duplicate junction box")
            points.append((x, y, z))
        if len(points) < 2:
            raise ValueError("expected at least two junction boxes")
        return points

    def connect(
        self, data: list[Point], limit: int | None = None
    ) -> tuple[list[int], int | None]:
        """Connect nearest pairs and return circuit sizes and the final product.

        Args:
            data: Junction-box coordinates.
            limit: Maximum pairs considered, including pairs already connected;
                None continues until every box is in one circuit.

        Returns:
            Descending circuit sizes and the X-coordinate product of the pair
            completing the circuit, or None when the limit stops it first.
        """
        parents = list(range(len(data)))
        sizes = [1] * len(data)

        def root(index: int) -> int:
            # Path compression and union by size keep component checks cheap.
            while parents[index] != index:
                parents[index] = parents[parents[index]]
                index = parents[index]
            return index

        edges = sorted(
            (sum((a - b) ** 2 for a, b in zip(data[i], data[j], strict=True)), i, j)
            for i, j in combinations(range(len(data)), 2)
        )
        components = len(data)
        final = None
        for step, (_, i, j) in enumerate(edges, 1):
            a, b = root(i), root(j)
            if a != b:
                if sizes[a] < sizes[b]:
                    a, b = b, a
                parents[b] = a
                sizes[a] += sizes[b]
                components -= 1
                if components == 1:
                    final = data[i][0] * data[j][0]
            if limit is not None and step >= limit or components == 1:
                break
        return sorted(
            (sizes[i] for i in range(len(data)) if parents[i] == i), reverse=True
        ), final

    def part1(self, data: list[Point]) -> int:
        """Multiply the three largest circuit sizes after 1,000 pair attempts."""
        return prod(self.connect(data, 1000)[0][:3])

    def part2(self, data: list[Point]) -> int:
        """Multiply X coordinates of the pair joining the final circuits."""
        result = self.connect(data)[1]
        if result is None:
            raise ValueError("junction boxes could not be connected")
        return result


solution = Puzzle(year=2025, day=8, title="Playground")
