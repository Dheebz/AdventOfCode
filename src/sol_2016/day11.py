"""2016 Day 11: Radioisotope Thermoelectric Generators."""

import re
from collections import deque
from itertools import combinations

from src.solution import Solution

type Pair = tuple[int, int]
type Data = tuple[Pair, ...]
ITEM = re.compile(r"(\w+)(?:-compatible)? (generator|microchip)")


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if len(lines) != 4:
            raise ValueError("expected four floors")
        items: dict[str, list[int]] = {}
        for floor, line in enumerate(lines):
            for element, kind in ITEM.findall(line):
                pair = items.setdefault(element, [-1, -1])
                index = 0 if kind == "generator" else 1
                if pair[index] != -1:
                    raise ValueError("duplicate component")
                pair[index] = floor
        if not items or any(-1 in pair for pair in items.values()):
            raise ValueError("every element needs a generator and microchip")
        return tuple(sorted((pair[0], pair[1]) for pair in items.values()))

    def safe(self, pairs: Data) -> bool:
        """Check that no unpaired chip shares a floor with another generator."""
        generators = {generator for generator, _ in pairs}
        return all(
            chip == generator or chip not in generators for generator, chip in pairs
        )

    def steps(self, data: Data) -> int:
        """Find the minimum safe elevator moves using breadth-first search.

        Element names do not affect safety, so sorting generator/chip floor
        pairs merges equivalent states while preserving each matched pair.
        """
        initial = (0, tuple(sorted(data)))
        if not self.safe(initial[1]):
            raise ValueError("initial floor configuration is unsafe")
        queue = deque([(initial, 0)])
        seen = {initial}
        while queue:
            (floor, pairs), steps = queue.popleft()
            if all(generator == 3 and chip == 3 for generator, chip in pairs):
                return steps
            items = [
                (i, kind)
                for i, pair in enumerate(pairs)
                for kind, location in enumerate(pair)
                if location == floor
            ]
            for next_floor in (floor + 1, floor - 1):
                # There is no reason to travel down when no item remains below.
                if not 0 <= next_floor < 4 or (
                    next_floor < floor
                    and not any(location < floor for pair in pairs for location in pair)
                ):
                    continue
                for count in (1, 2):
                    for group in combinations(items, count):
                        next_pairs = [list(pair) for pair in pairs]
                        for i, kind in group:
                            next_pairs[i][kind] = next_floor
                        canonical = tuple(
                            sorted((pair[0], pair[1]) for pair in next_pairs)
                        )
                        state = (next_floor, canonical)
                        if state not in seen and self.safe(canonical):
                            seen.add(state)
                            queue.append((state, steps + 1))
        raise ValueError("no solution for this floor configuration")

    def part1(self, data: Data) -> int:
        return self.steps(data)

    def part2(self, data: Data) -> int:
        return self.steps((*data, (0, 0), (0, 0)))


solution = Puzzle(year=2016, day=11, title="Radioisotope Thermoelectric Generators")
