"""2015 Day 24: It Hangs in the Balance."""

from functools import cache
from itertools import combinations
from math import prod

from src.solution import Solution


class Puzzle(Solution[tuple[int, ...]]):
    def parse(self, text: str) -> tuple[int, ...]:
        try:
            packages = tuple(int(line) for line in text.splitlines())
        except ValueError as error:
            raise ValueError("expected integer weights") from error
        if not packages or any(weight <= 0 for weight in packages):
            raise ValueError("expected positive package weights")
        return packages

    def best(self, data: tuple[int, ...], groups: int) -> int:
        """Find the smallest feasible first group, minimizing its weight product.

        A candidate is valid only if the remaining packages also partition into
        equal-weight groups. Indices preserve distinct packages with equal weight.

        Args:
            data: Package weights, including any duplicates.
            groups: Number of equal-weight groups required.

        Returns:
            The minimum quantum entanglement among smallest feasible first groups.

        Raises:
            ValueError: If the weights cannot be partitioned as requested.
        """
        total = sum(data)
        if total % groups:
            raise ValueError("weights cannot be divided equally")
        target = total // groups

        @cache
        def can_partition(remaining: tuple[int, ...], count: int) -> bool:
            if count == 1:
                return sum(remaining) == target
            for size in range(1, len(remaining) + 1):
                for indices in combinations(range(len(remaining)), size):
                    if sum(remaining[i] for i in indices) == target:
                        chosen = set(indices)
                        if can_partition(
                            tuple(
                                v for i, v in enumerate(remaining) if i not in chosen
                            ),
                            count - 1,
                        ):
                            return True
            return False

        for size in range(1, len(data) + 1):
            candidates = []
            for indices in combinations(range(len(data)), size):
                if sum(data[i] for i in indices) == target:
                    candidates.append((prod(data[i] for i in indices), indices))
            for quantum, indices in sorted(candidates):
                chosen = set(indices)
                if can_partition(
                    tuple(v for i, v in enumerate(data) if i not in chosen), groups - 1
                ):
                    return quantum
        raise ValueError("weights cannot be partitioned")

    def part1(self, data: tuple[int, ...]) -> int:
        return self.best(data, 3)

    def part2(self, data: tuple[int, ...]) -> int:
        return self.best(data, 4)


solution = Puzzle(year=2015, day=24, title="It Hangs in the Balance")
