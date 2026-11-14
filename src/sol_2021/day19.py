"""Beacon Scanner -- Advent of Code 2021 Day 19."""

from __future__ import annotations

from itertools import combinations

from src.solution import Solution

Point = tuple[int, int, int]
Scanner = list[Point]


def parse_input(raw: str) -> list[Scanner]:
    """Parse the beacon scanner inputs.

    Args:
        raw: Scanner blocks separated by blank lines.

    Returns:
        List of scanners, each with beacon coordinates.
    """
    scanners: list[Scanner] = []
    for block in raw.strip().split("\n\n"):
        lines = block.splitlines()[1:]  # skip header
        beacons: Scanner = []
        for line in lines:
            x, y, z = (int(value) for value in line.split(","))
            beacons.append((x, y, z))
        scanners.append(beacons)
    return scanners


def all_rotations(point: Point) -> list[Point]:
    """Generate all 24 rotations of a 3D point.

    Args:
        point: Original 3D point.

    Returns:
        List of rotated versions of the point.
    """
    x, y, z = point
    return [
        (x, y, z),
        (x, -y, -z),
        (x, z, -y),
        (x, -z, y),
        (-x, y, -z),
        (-x, -y, z),
        (-x, z, y),
        (-x, -z, -y),
        (y, x, -z),
        (y, -x, z),
        (y, z, x),
        (y, -z, -x),
        (-y, x, z),
        (-y, -x, -z),
        (-y, z, -x),
        (-y, -z, x),
        (z, x, y),
        (z, -x, -y),
        (z, y, -x),
        (z, -y, x),
        (-z, x, -y),
        (-z, -x, y),
        (-z, y, x),
        (-z, -y, -x),
    ]


ROTATION_CACHE: dict[Point, list[Point]] = {}


def rotated(point: Point) -> list[Point]:
    """Return cached rotations for a point.

    Args:
        point: Coordinates to rotate.

    Returns:
        List of precomputed rotations.
    """
    if point not in ROTATION_CACHE:
        ROTATION_CACHE[point] = all_rotations(point)
    return ROTATION_CACHE[point]


def match_scanner(known: set[Point], scanner: Scanner) -> tuple[Point, Scanner] | None:
    """Try to align a scanner with an already placed set of beacons.

    Args:
        known: Beacons already placed in the master map.
        scanner: Scanner to align.

    Returns:
        Tuple of offset and aligned beacon list when a match is found, otherwise None.
    """
    rotated_scanners = list(zip(*[rotated(p) for p in scanner], strict=False))
    for variant in rotated_scanners:
        # Twelve beacon pairs with the same translation establish the required
        # overlap for this orientation without comparing every aligned set.
        deltas: dict[Point, int] = {}
        for beacon in variant:
            for ref in known:
                delta = (ref[0] - beacon[0], ref[1] - beacon[1], ref[2] - beacon[2])
                deltas[delta] = deltas.get(delta, 0) + 1
                if deltas[delta] >= 12:
                    aligned = [
                        (b[0] + delta[0], b[1] + delta[1], b[2] + delta[2])
                        for b in variant
                    ]
                    return delta, aligned
    return None


def align_scanners(scanners: list[Scanner]) -> tuple[set[Point], list[Point]]:
    """Align all scanners and accumulate beacons/positions.

    Args:
        scanners: Input scanners to align.

    Returns:
        Tuple of all beacons and scanner positions.
    """
    placed = {tuple(b) for b in scanners[0]}
    scanner_positions: list[Point] = [(0, 0, 0)]
    remaining = scanners[1:]

    while remaining:
        next_remaining = []
        for scanner in remaining:
            match = match_scanner(placed, scanner)
            if match:
                offset, aligned = match
                scanner_positions.append(offset)
                placed.update(aligned)
            else:
                next_remaining.append(scanner)
        if len(next_remaining) == len(remaining):
            raise ValueError("could not align all scanners")
        remaining = next_remaining
    return placed, scanner_positions


def manhattan(a: Point, b: Point) -> int:
    """Compute the Manhattan distance between two points.

    Args:
        a: First point.
        b: Second point.

    Returns:
        Manhattan distance between the points.
    """
    return sum(abs(x - y) for x, y in zip(a, b, strict=False))


def solve_part_one(scanners: list[Scanner]) -> int:
    """Count unique beacons after aligning all scanners.

    Args:
        scanners: Parsed scanner inputs.

    Returns:
        Total number of distinct beacons.
    """
    beacons, _ = align_scanners(scanners)
    return len(beacons)


def solve_part_two(scanners: list[Scanner]) -> int:
    """Find the largest Manhattan distance between any two scanners.

    Args:
        scanners: Parsed scanner inputs.

    Returns:
        Maximum Manhattan distance between scanner positions.
    """
    _, positions = align_scanners(scanners)
    return max(manhattan(a, b) for a, b in combinations(positions, 2))


class Puzzle(Solution[list[Scanner]]):
    def parse(self, text: str) -> list[Scanner]:
        """Parse the beacon scanner inputs."""
        return parse_input(text)

    def part1(self, data: list[Scanner]) -> int:
        """Count unique beacons after aligning all scanners."""
        return solve_part_one(data)

    def part2(self, data: list[Scanner]) -> int:
        """Find the largest Manhattan distance between any two scanners."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=19, title="Beacon Scanner")
