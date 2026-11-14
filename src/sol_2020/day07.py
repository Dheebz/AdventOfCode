"""2020 Day 7: Handy Haversacks."""

import re
from functools import cache

from src.solution import Solution

type Data = dict[str, tuple[tuple[int, str], ...]]
RULE = re.compile(r"([a-z]+ [a-z]+) bags contain (.+)\.")
ITEM = re.compile(r"(\d+) ([a-z]+ [a-z]+) bags?")


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        rules = {}
        for number, line in enumerate(text.splitlines(), 1):
            match = RULE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid bag rule")
            color, contents = match.groups()
            if color in rules:
                raise ValueError(f"line {number}: duplicate bag rule")
            items = []
            if contents != "no other bags":
                for part in contents.split(", "):
                    item = ITEM.fullmatch(part)
                    if not item or int(item[1]) < 1:
                        raise ValueError(f"line {number}: invalid contents")
                    items.append((int(item[1]), item[2]))
            rules[color] = tuple(items)
        if any(child not in rules for items in rules.values() for _, child in items):
            raise ValueError("missing bag rule")
        return rules

    def part1(self, data: Data) -> int:
        reachable = {"shiny gold"}
        while True:
            expanded = reachable | {
                color
                for color, items in data.items()
                if any(child in reachable for _, child in items)
            }
            if expanded == reachable:
                return len(reachable - {"shiny gold"})
            reachable = expanded

    def part2(self, data: Data) -> int:
        active: set[str] = set()

        @cache
        def count(color: str) -> int:
            if color in active:
                raise ValueError("cyclic bag rules")
            active.add(color)
            result = sum(amount * (1 + count(child)) for amount, child in data[color])
            active.remove(color)
            return result

        if "shiny gold" not in data:
            raise ValueError("missing shiny gold bag")
        return count("shiny gold")


solution = Puzzle(year=2020, day=7, title="Handy Haversacks")
