"""2018 Day 23: Experimental Emergency Teleportation."""

import heapq
import re

from src.solution import Solution

type Bot = tuple[int, int, int, int]
LINE = re.compile(r"pos=<(-?\d+),(-?\d+),(-?\d+)>, r=(\d+)")


class Puzzle(Solution[list[Bot]]):
    def parse(self, text: str) -> list[Bot]:
        bots = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid nanobot")
            x, y, z, radius = map(int, match.groups())
            bots.append((x, y, z, radius))
        if not bots:
            raise ValueError("no nanobots")
        return bots

    def part1(self, data: list[Bot]) -> int:
        x, y, z, radius = max(data, key=lambda bot: bot[3])
        return sum(
            abs(x - bx) + abs(y - by) + abs(z - bz) <= radius for bx, by, bz, _ in data
        )

    def part2(self, data: list[Bot]) -> int:
        low = min(min(x - r, y - r, z - r) for x, y, z, r in data)
        high = max(max(x + r, y + r, z + r) for x, y, z, r in data)
        size = 1
        while size < high - low + 1:
            size *= 2

        def distance(value: int, start: int, width: int) -> int:
            return max(start - value, 0, value - (start + width - 1))

        def priority(
            x: int, y: int, z: int, width: int
        ) -> tuple[int, int, int, int, int, int]:
            # Intersection count bounds coverage from above, while origin
            # distance bounds the best point from below. A unit cube therefore
            # popped first is an optimum under both puzzle tie-breaks.
            coverage = sum(
                distance(bx, x, width) + distance(by, y, width) + distance(bz, z, width)
                <= radius
                for bx, by, bz, radius in data
            )
            origin = (
                distance(0, x, width) + distance(0, y, width) + distance(0, z, width)
            )
            return -coverage, origin, width, x, y, z

        queue = [priority(low, low, low, size)]
        while queue:
            _, origin, width, x, y, z = heapq.heappop(queue)
            if width == 1:
                return origin
            half = width // 2
            for dx in (0, half):
                for dy in (0, half):
                    for dz in (0, half):
                        heapq.heappush(queue, priority(x + dx, y + dy, z + dz, half))
        raise AssertionError("unreachable")


solution = Puzzle(year=2018, day=23, title="Experimental Emergency Teleportation")
