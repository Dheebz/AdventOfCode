"""2020 Day 16: Ticket Translation."""

import re
from math import prod

from src.solution import Solution

type Rules = dict[str, tuple[tuple[int, int], tuple[int, int]]]
type Data = tuple[Rules, list[int], list[list[int]]]
RULE = re.compile(r"([a-z ]+): (\d+)-(\d+) or (\d+)-(\d+)")


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        try:
            rules_text, yours, nearby = text.strip().split("\n\n")
            rules = {}
            for line in rules_text.splitlines():
                match = RULE.fullmatch(line)
                if not match or match[1] in rules:
                    raise ValueError
                name, a, b, c, d = match.groups()
                if int(a) > int(b) or int(c) > int(d):
                    raise ValueError
                rules[name] = ((int(a), int(b)), (int(c), int(d)))
            your_lines, nearby_lines = yours.splitlines(), nearby.splitlines()
            if (
                len(your_lines) != 2
                or your_lines[0] != "your ticket:"
                or nearby_lines[0] != "nearby tickets:"
            ):
                raise ValueError
            ticket = list(map(int, your_lines[1].split(",")))
            tickets = [list(map(int, line.split(","))) for line in nearby_lines[1:]]
            if (
                not rules
                or len(ticket) != len(rules)
                or any(len(other) != len(ticket) for other in tickets)
            ):
                raise ValueError
            return rules, ticket, tickets
        except (ValueError, IndexError) as error:
            raise ValueError("invalid ticket notes") from error

    def valid(
        self, value: int, ranges: tuple[tuple[int, int], tuple[int, int]]
    ) -> bool:
        return any(low <= value <= high for low, high in ranges)

    def part1(self, data: Data) -> int:
        rules, _, tickets = data
        return sum(
            value
            for ticket in tickets
            for value in ticket
            if not any(self.valid(value, ranges) for ranges in rules.values())
        )

    def fields(self, data: Data) -> dict[str, int]:
        """Find the unique rule-to-column assignment for valid tickets.

        Args:
            data: Field rules, your ticket, and nearby tickets.

        Returns:
            Each field name mapped to its zero-based column index.

        Raises:
            ValueError: If there is no assignment or more than one assignment.
        """
        rules, yours, tickets = data
        valid = [
            ticket
            for ticket in tickets
            if all(
                any(self.valid(value, ranges) for ranges in rules.values())
                for value in ticket
            )
        ] + [yours]
        possible = {
            name: {
                i
                for i in range(len(yours))
                if all(self.valid(ticket[i], ranges) for ticket in valid)
            }
            for name, ranges in rules.items()
        }

        def solve(
            pending: dict[str, set[int]], chosen: dict[str, int]
        ) -> list[dict[str, int]]:
            if not pending:
                return [chosen]
            # Try the most constrained field first and stop after a second
            # solution, since uniqueness matters more than enumerating them.
            name = min(pending, key=lambda key: len(pending[key]))
            results = []
            for index in pending[name]:
                rest = {
                    key: options - {index}
                    for key, options in pending.items()
                    if key != name
                }
                if all(rest.values()):
                    results.extend(solve(rest, chosen | {name: index}))
                    if len(results) > 1:
                        break
            return results

        solutions = solve(possible, {})
        if len(solutions) != 1:
            raise ValueError("ticket fields have no unique mapping")
        return solutions[0]

    def part2(self, data: Data) -> int:
        return prod(
            data[1][index]
            for name, index in self.fields(data).items()
            if name.startswith("departure")
        )


solution = Puzzle(year=2020, day=16, title="Ticket Translation")
