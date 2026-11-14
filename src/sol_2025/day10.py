"""2025 Day 10: Factory."""

import re
from collections import defaultdict
from functools import cache

from src.solution import Solution

type Machine = tuple[int, tuple[tuple[int, ...], ...], tuple[int, ...]]
LINE = re.compile(r"\[([.#]+)\] ((?:\([\d,]+\) )+)\{([\d,]+)\}")


class Puzzle(Solution[list[Machine]]):
    """Configure factory lights and joltage counters with button presses."""

    def parse(self, text: str) -> list[Machine]:
        """Read each machine's target lights, button wiring, and joltages."""
        machines = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid machine")
            lights, wiring, raw_jolts = match.groups()
            jolts = tuple(map(int, raw_jolts.split(",")))
            buttons = tuple(
                tuple(map(int, button.split(",")))
                for button in re.findall(r"\(([\d,]+)\)", wiring)
            )
            if len(jolts) != len(lights) or any(
                len(button) != len(set(button))
                or any(index >= len(lights) for index in button)
                for button in buttons
            ):
                raise ValueError(f"line {number}: invalid button or target")
            target = sum(1 << i for i, light in enumerate(lights) if light == "#")
            machines.append((target, buttons, jolts))
        return machines

    def subsets(
        self, buttons: tuple[tuple[int, ...], ...], dimensions: int
    ) -> dict[int, list[tuple[int, tuple[int, ...]]]]:
        """Group zero-or-one button press combinations by output parity.

        Each choice retains its press count and contribution in every dimension.
        """
        choices: dict[int, list[tuple[int, tuple[int, ...]]]] = defaultdict(list)
        vectors = [
            tuple(int(i in button) for i in range(dimensions)) for button in buttons
        ]
        sums = [(0, (0,) * dimensions)]
        for vector in vectors:
            sums += [
                (cost + 1, tuple(a + b for a, b in zip(total, vector, strict=True)))
                for cost, total in sums
            ]
        for cost, total in sums:
            parity = sum((value % 2) << i for i, value in enumerate(total))
            choices[parity].append((cost, total))
        return dict(choices)

    def part1(self, data: list[Machine]) -> int:
        """Sum minimum presses required to configure the indicator lights."""
        total = 0
        for target, buttons, jolts in data:
            choices = self.subsets(buttons, len(jolts))
            if target not in choices:
                raise ValueError("lights cannot be configured")
            total += min(cost for cost, _ in choices[target])
        return total

    def joltage(
        self, buttons: tuple[tuple[int, ...], ...], target: tuple[int, ...]
    ) -> int:
        """Find the fewest button presses to produce each joltage target.

        Raises:
            ValueError: If no combination of button presses reaches the target.
        """
        choices = self.subsets(buttons, len(target))
        infinity = 10**20

        @cache
        def solve(remaining: tuple[int, ...]) -> int:
            if not any(remaining):
                return 0
            parity = sum((value % 2) << i for i, value in enumerate(remaining))
            best = infinity
            for cost, contribution in choices.get(parity, []):
                if any(a > b for a, b in zip(contribution, remaining, strict=True)):
                    continue
                # Remove one parity-matching subset; every remaining button
                # count is even, so solve the halved target and double its cost.
                reduced = tuple(
                    (b - a) // 2 for a, b in zip(contribution, remaining, strict=True)
                )
                best = min(best, cost + 2 * solve(reduced))
            return best

        result = solve(target)
        if result >= infinity:
            raise ValueError("joltage cannot be configured")
        return result

    def part2(self, data: list[Machine]) -> int:
        """Sum minimum presses required to reach all joltage targets."""
        return sum(self.joltage(buttons, jolts) for _, buttons, jolts in data)


solution = Puzzle(year=2025, day=10, title="Factory")
