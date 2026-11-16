"""2023 Day 22: Sand Slabs."""

from __future__ import annotations

from collections import deque

from src.solution import Solution

Brick = tuple[int, int, int, int, int, int]


def parse_input(raw: str) -> list[Brick]:
    """Parse brick coordinates."""
    bricks: list[Brick] = []
    for line in raw.strip().splitlines():
        start, end = line.split("~")
        x1, y1, z1 = (int(v) for v in start.split(","))
        x2, y2, z2 = (int(v) for v in end.split(","))
        x1, x2 = sorted((x1, x2))
        y1, y2 = sorted((y1, y2))
        z1, z2 = sorted((z1, z2))
        bricks.append((x1, y1, z1, x2, y2, z2))
    bricks.sort(key=lambda b: b[2])
    return bricks


def settle(bricks: list[Brick]) -> list[Brick]:
    """Drop bricks in increasing initial height until they rest.

    Args:
        bricks: Bricks sorted by their lower Z coordinate.

    Returns:
        Settled bricks in the same order, resting on the highest occupied
        position under their footprint or on the ground.
    """
    heights: dict[tuple[int, int], tuple[int, int]] = {}  # (x,y) -> (top z, brick id)
    settled: list[Brick] = []
    for idx, brick in enumerate(bricks):
        x1, y1, z1, x2, y2, z2 = brick
        max_under = 0
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                max_under = max(max_under, heights.get((x, y), (0, -1))[0])
        drop = z1 - (max_under + 1)
        new_z1 = z1 - drop
        new_z2 = z2 - drop
        settled_brick = (x1, y1, new_z1, x2, y2, new_z2)
        settled.append(settled_brick)
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                heights[(x, y)] = (new_z2, idx)
    return settled


def overlaps_xy(a: Brick, b: Brick) -> bool:
    """Check if bricks overlap in x,y footprint."""
    return not (a[3] < b[0] or b[3] < a[0] or a[4] < b[1] or b[4] < a[1])


def build_support_graph(
    bricks: list[Brick],
) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    """Return (supports_from, supported_by)."""
    supports_from: dict[int, list[int]] = {i: [] for i in range(len(bricks))}
    supported_by: dict[int, list[int]] = {i: [] for i in range(len(bricks))}
    for i, a in enumerate(bricks):
        for j, b in enumerate(bricks):
            if i == j:
                continue
            if a[5] + 1 == b[2] and overlaps_xy(a, b):
                supports_from[i].append(j)
                supported_by[j].append(i)
    return supports_from, supported_by


def solve_part_one(bricks: list[Brick]) -> int:
    """Bricks that can be safely removed."""
    settled = settle(bricks)
    supports_from, supported_by = build_support_graph(settled)
    safe = 0
    for _i, supported in supports_from.items():
        if all(len(supported_by[j]) > 1 for j in supported):
            safe += 1
    return safe


def solve_part_two(bricks: list[Brick]) -> int:
    """Total number of bricks that would fall if each brick were removed."""
    settled = settle(bricks)
    supports_from, supported_by = build_support_graph(settled)
    total = 0
    for start in range(len(settled)):
        falling = set([start])
        queue = deque([start])
        while queue:
            b = queue.popleft()
            for above in supports_from[b]:
                if above in falling:
                    continue
                if all(supporter in falling for supporter in supported_by[above]):
                    falling.add(above)
                    queue.append(above)
        total += len(falling) - 1  # exclude the initial removed brick
    return total


type Data = list[Brick]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=22, title="Sand Slabs")
