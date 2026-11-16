"""2018 Day 12: Subterranean Sustainability."""

from src.solution import Solution

type Data = tuple[frozenset[int], frozenset[str]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if not lines or not lines[0].startswith("initial state: "):
            raise ValueError("expected initial state")
        initial = lines[0].removeprefix("initial state: ")
        if not initial or set(initial) - {".", "#"}:
            raise ValueError("invalid initial state")
        rules = set()
        seen = set()
        for number, line in enumerate(lines[1:], 2):
            if not line:
                continue
            parts = line.split(" => ")
            if (
                len(parts) != 2
                or len(parts[0]) != 5
                or set(parts[0]) - {".", "#"}
                or parts[1] not in {".", "#"}
                or parts[0] in seen
            ):
                raise ValueError(f"line {number}: invalid rule")
            seen.add(parts[0])
            if parts[1] == "#":
                rules.add(parts[0])
        if "....." in rules:
            raise ValueError("rule would create infinitely many plants")
        return frozenset(i for i, char in enumerate(initial) if char == "#"), frozenset(
            rules
        )

    def sum_after(self, data: Data, generations: int) -> int:
        """Sum occupied pot indices after the requested number of generations.

        Recurring shapes evolve identically up to translation, allowing entire
        cycles to be skipped while retaining the shift in pot indices.
        """
        plants, rules = data
        current = set(plants)
        seen: dict[tuple[int, ...], tuple[int, int]] = {}
        generation = 0
        while generation < generations and current:
            left = min(current)
            # Normalize position so a translating pattern has the same key.
            shape = tuple(sorted(position - left for position in current))
            if shape in seen:
                old_generation, old_left = seen[shape]
                cycle = generation - old_generation
                repeats = (generations - generation) // cycle
                if repeats:
                    shift = repeats * (left - old_left)
                    current = {position + shift for position in current}
                    generation += repeats * cycle
                    continue
            else:
                seen[shape] = (generation, left)
            current = {
                position
                for position in range(min(current) - 2, max(current) + 3)
                if "".join(
                    "#" if position + offset in current else "."
                    for offset in range(-2, 3)
                )
                in rules
            }
            generation += 1
        return sum(current)

    def part1(self, data: Data) -> int:
        return self.sum_after(data, 20)

    def part2(self, data: Data) -> int:
        return self.sum_after(data, 50000000000)


solution = Puzzle(year=2018, day=12, title="Subterranean Sustainability")
