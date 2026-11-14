"""2025 Day 12: Christmas Tree Farm."""

import re
from functools import cache

from src.solution import Solution

type Point = tuple[int, int]
type Shape = frozenset[Point]
type Region = tuple[int, int, tuple[int, ...]]
type Data = tuple[list[Shape], list[Region]]


class Puzzle(Solution[Data]):
    """Test whether present shapes fit inside the available regions."""

    def parse(self, text: str) -> Data:
        """Read present shapes and region dimensions with their required counts."""
        try:
            blocks = text.strip().split("\n\n")
            shapes = []
            for index, block in enumerate(blocks[:-1]):
                lines = block.splitlines()
                if (
                    lines[0] != f"{index}:"
                    or len(lines) < 2
                    or not lines[1]
                    or any(
                        len(line) != len(lines[1]) or set(line) - {".", "#"}
                        for line in lines[1:]
                    )
                ):
                    raise ValueError
                shape = frozenset(
                    (x, y)
                    for y, line in enumerate(lines[1:])
                    for x, char in enumerate(line)
                    if char == "#"
                )
                if not shape:
                    raise ValueError
                shapes.append(shape)
            regions = []
            for line in blocks[-1].splitlines():
                match = re.fullmatch(r"(\d+)x(\d+): ([\d ]+)", line)
                if not match:
                    raise ValueError
                width, height = int(match[1]), int(match[2])
                counts = tuple(map(int, match[3].split()))
                if width < 1 or height < 1 or len(counts) != len(shapes):
                    raise ValueError
                regions.append((width, height, counts))
            if not shapes or not regions:
                raise ValueError
            return shapes, regions
        except (ValueError, IndexError) as error:
            raise ValueError("invalid present shapes or regions") from error

    def variants(self, shape: Shape) -> set[Shape]:
        """Return unique rotations and reflections translated to the origin."""
        result = set()
        current = shape
        for _ in range(4):
            for points in (current, frozenset((-x, y) for x, y in current)):
                min_x = min(x for x, _ in points)
                min_y = min(y for _, y in points)
                result.add(frozenset((x - min_x, y - min_y) for x, y in points))
            current = frozenset((-y, x) for x, y in current)
        return result

    def fits(self, shapes: list[Shape], region: Region) -> bool:
        """Decide whether the required presents can be packed without overlap.

        Area and disjoint bounding boxes give cheap rejection and acceptance;
        ambiguous cases use memoized search over cell-bitmask placements.
        """
        width, height, counts = region
        if (
            sum(len(shape) * count for shape, count in zip(shapes, counts, strict=True))
            > width * height
        ):
            return False
        # A separate square for each present gives a constructive packing.
        box = max(max(max(x, y) for x, y in shape) + 1 for shape in shapes)
        if sum(counts) <= (width // box) * (height // box):
            return True
        placements = []
        for shape in shapes:
            masks = set()
            for variant in self.variants(shape):
                variant_width = max(x for x, _ in variant) + 1
                variant_height = max(y for _, y in variant) + 1
                for dy in range(height - variant_height + 1):
                    for dx in range(width - variant_width + 1):
                        masks.add(
                            sum(1 << ((y + dy) * width + x + dx) for x, y in variant)
                        )
            placements.append(tuple(masks))

        @cache
        def search(occupied: int, remaining: tuple[int, ...]) -> bool:
            if not any(remaining):
                return True
            # Branch on the shape with fewest legal placements to reject
            # impossible packings before exploring less constrained shapes.
            best_type = -1
            best_options: list[int] | None = None
            for index, count in enumerate(remaining):
                if not count:
                    continue
                options = [mask for mask in placements[index] if not mask & occupied]
                if len(options) < count:
                    return False
                if best_options is None or len(options) < len(best_options):
                    best_type, best_options = index, options
            assert best_options is not None
            next_counts = list(remaining)
            next_counts[best_type] -= 1
            return any(
                search(occupied | mask, tuple(next_counts)) for mask in best_options
            )

        return search(0, counts)

    def part1(self, data: Data) -> int:
        """Count regions that can accommodate all their required presents."""
        shapes, regions = data
        return sum(self.fits(shapes, region) for region in regions)

    def part2(self, data: Data) -> None:
        """Return None because the final day has no second puzzle."""
        return None


solution = Puzzle(year=2025, day=12, title="Christmas Tree Farm")
