"""Monkey in the Middle -- Advent of Code 2022 Day 11."""

from __future__ import annotations

from collections.abc import Callable
from math import prod

from src.solution import Solution


class Monkey:
    """Track monkey state for the circus simulation.

    Attributes:
        items: Current worry levels held by the monkey.
        operation: Function used to update worry levels.
        divisor: Divisor used to decide throwing direction.
        target_true: Index of the monkey that receives the item when the test passes.
        target_false: Index of the monkey that receives the item otherwise.
        inspected: Count of items this monkey has inspected.
    """

    def __init__(
        self,
        items: list[int],
        operation: Callable[[int], int],
        divisor: int,
        target_true: int,
        target_false: int,
    ) -> None:
        """Initialize a monkey with its instructions.

        Args:
            items: Initial worry levels held by the monkey.
            operation: Operation defining worry adjustments.
            divisor: Divisor used to test the worry level.
            target_true: Monkey index to receive when the test passes.
            target_false: Monkey index to receive when the test fails.
        """
        self.items = items
        self.operation = operation
        self.divisor = divisor
        self.target_true = target_true
        self.target_false = target_false
        self.inspected = 0


def clone_monkeys(monkeys: list[Monkey]) -> list[Monkey]:
    """Clone each monkey so simulations can run independently.

    Args:
        monkeys: List of monkeys to clone.

    Returns:
        Deep copy of the provided monkey list.
    """
    clones: list[Monkey] = []
    for m in monkeys:
        clone = Monkey(
            m.items.copy(), m.operation, m.divisor, m.target_true, m.target_false
        )
        clones.append(clone)
    return clones


def simulate(monkeys: list[Monkey], rounds: int, relief: bool) -> int:
    """Simulate the monkey inspections for the provided number of rounds.

    Args:
        monkeys: Base monkey configuration to simulate.
        rounds: Number of rounds to perform.
        relief: Whether to apply the relief division by 3.

    Returns:
        Product of the inspection counts of the two busiest monkeys.
    """
    monkeys = clone_monkeys(monkeys)
    # Reducing modulo the product preserves divisibility by every monkey's
    # divisor, preventing explosive growth in the no-relief simulation.
    modulus = prod(m.divisor for m in monkeys)

    for _ in range(rounds):
        for monkey in monkeys:
            idx = 0
            while idx < len(monkey.items):
                item = monkey.items[idx]
                idx += 1
                item = monkey.operation(item)
                if relief:
                    item //= 3
                else:
                    item %= modulus
                target = (
                    monkey.target_true
                    if item % monkey.divisor == 0
                    else monkey.target_false
                )
                monkeys[target].items.append(item)
                monkey.inspected += 1
            monkey.items.clear()

    counts = sorted((m.inspected for m in monkeys), reverse=True)
    return counts[0] * counts[1]


type Data = list[Monkey]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[Monkey]:
        """Parse the text monkey descriptions into usable ``Monkey`` objects.

        Args:
            text: Input text separating monkeys with a blank line.

        Returns:
            List of configured ``Monkey`` instances.
        """
        monkeys: list[Monkey] = []
        for block in text.strip().split("\n\n"):
            lines = block.splitlines()
            items = [int(x.strip()) for x in lines[1].split(":")[1].split(",")]
            op_parts = lines[2].split("=")[1].strip().split()
            if op_parts[1] == "*":
                if op_parts[2] == "old":

                    def operation(old: int) -> int:
                        return old * old
                else:
                    factor = int(op_parts[2])

                    def operation(old: int, f: int = factor) -> int:
                        return old * f
            else:
                add = int(op_parts[2])

                def operation(old: int, a: int = add) -> int:
                    return old + a

            divisor = int(lines[3].split()[-1])
            target_true = int(lines[4].split()[-1])
            target_false = int(lines[5].split()[-1])
            monkeys.append(Monkey(items, operation, divisor, target_true, target_false))
        return monkeys

    def part1(self, monkeys: list[Monkey]) -> int:
        """Run the simulation for 20 rounds with relief applied.

        Args:
            monkeys: Monkey configuration returned by `parse`.

        Returns:
            Monkey business metric after 20 rounds.
        """
        return simulate(monkeys, rounds=20, relief=True)

    def part2(self, monkeys: list[Monkey]) -> int:
        """Run the simulation for 10000 rounds without relief, using modular reduction.

        Args:
            monkeys: Monkey configuration returned by `parse`.

        Returns:
            Monkey business metric after 10000 rounds.
        """
        return simulate(monkeys, rounds=10_000, relief=False)


solution = Puzzle(year=2022, day=11, title="Monkey in the Middle")
