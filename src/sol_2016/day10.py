"""2016 Day 10: Balance Bots."""

import re
from collections import defaultdict, deque
from math import prod

from src.solution import Solution

type Destination = tuple[str, int]
type Data = tuple[list[tuple[int, int]], dict[int, tuple[Destination, Destination]]]
VALUE = re.compile(r"value (\d+) goes to bot (\d+)")
RULE = re.compile(
    r"bot (\d+) gives low to (bot|output) (\d+) and high to (bot|output) (\d+)"
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        values = []
        rules = {}
        for number, line in enumerate(text.splitlines(), 1):
            if match := VALUE.fullmatch(line):
                value, bot = map(int, match.groups())
                values.append((bot, value))
            elif match := RULE.fullmatch(line):
                bot, low_type, low, high_type, high = match.groups()
                if int(bot) in rules:
                    raise ValueError(f"line {number}: duplicate bot rule")
                rules[int(bot)] = ((low_type, int(low)), (high_type, int(high)))
            else:
                raise ValueError(f"line {number}: invalid bot instruction")
        return values, rules

    def run(
        self, data: Data
    ) -> tuple[list[tuple[int, int, int]], dict[int, list[int]]]:
        values, rules = data
        bots: dict[int, list[int]] = defaultdict(list)
        outputs: dict[int, list[int]] = defaultdict(list)
        ready: deque[int] = deque()
        comparisons = []
        for bot, value in values:
            bots[bot].append(value)
            if len(bots[bot]) == 2:
                ready.append(bot)
        while ready:
            bot = ready.popleft()
            if len(bots[bot]) != 2 or bot not in rules:
                raise ValueError(f"bot {bot} cannot give its chips")
            low, high = sorted(bots[bot])
            bots[bot].clear()
            comparisons.append((bot, low, high))
            for (kind, destination), value in zip(rules[bot], (low, high), strict=True):
                if kind == "output":
                    outputs[destination].append(value)
                else:
                    bots[destination].append(value)
                    if len(bots[destination]) == 2:
                        ready.append(destination)
                    elif len(bots[destination]) > 2:
                        raise ValueError(f"bot {destination} has too many chips")
        return comparisons, dict(outputs)

    def part1(self, data: Data) -> int:
        matches = [
            bot for bot, low, high in self.run(data)[0] if (low, high) == (17, 61)
        ]
        if len(matches) != 1:
            raise ValueError("expected one bot comparing 17 and 61")
        return matches[0]

    def part2(self, data: Data) -> int:
        outputs = self.run(data)[1]
        try:
            return prod(outputs[index][0] for index in range(3))
        except (KeyError, IndexError) as error:
            raise ValueError("outputs 0, 1 and 2 must each contain a chip") from error


solution = Puzzle(year=2016, day=10, title="Balance Bots")
