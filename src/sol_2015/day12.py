"""2015 Day 12: JSAbacusFramework.io."""

import json

from src.solution import Solution


class Puzzle(Solution[object]):
    def parse(self, text: str) -> object:
        try:
            return json.loads(text)
        except json.JSONDecodeError as error:
            raise ValueError(f"invalid JSON: {error.msg}") from error

    def total(self, value: object, *, ignore_red: bool) -> int:
        # Exact type checking excludes JSON booleans, which subclass int in Python.
        if type(value) is int:
            return value
        if isinstance(value, list):
            return sum(self.total(item, ignore_red=ignore_red) for item in value)
        if isinstance(value, dict):
            if ignore_red and "red" in value.values():
                return 0
            return sum(
                self.total(item, ignore_red=ignore_red) for item in value.values()
            )
        return 0

    def part1(self, data: object) -> int:
        return self.total(data, ignore_red=False)

    def part2(self, data: object) -> int:
        return self.total(data, ignore_red=True)


solution = Puzzle(year=2015, day=12, title="JSAbacusFramework.io")
