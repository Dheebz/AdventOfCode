"""2015 Day 19: Medicine for Rudolph."""

import re
from collections import defaultdict, deque

from src.solution import Solution

type Data = tuple[list[tuple[str, str]], str]
TOKEN = re.compile(r"e|[A-Z][a-z]?")


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        try:
            rules_text, molecule = text.strip().split("\n\n")
            rules = [tuple(line.split(" => ")) for line in rules_text.splitlines()]
            if any(
                len(rule) != 2
                or not all(
                    part and "".join(TOKEN.findall(part)) == part for part in rule
                )
                for rule in rules
            ):
                raise ValueError
            if not molecule or "".join(TOKEN.findall(molecule)) != molecule:
                raise ValueError
            return [(rule[0], rule[1]) for rule in rules], molecule
        except ValueError as error:
            raise ValueError("expected replacement rules and a molecule") from error

    def replacements(self, molecule: str, source: str, target: str) -> set[str]:
        """Replace one matching element sequence at each possible token position."""
        tokens = TOKEN.findall(molecule)
        pattern = TOKEN.findall(source)
        return {
            "".join(tokens[:i]) + target + "".join(tokens[i + len(pattern) :])
            for i in range(len(tokens) - len(pattern) + 1)
            if tokens[i : i + len(pattern)] == pattern
        }

    def part1(self, data: Data) -> int:
        rules, molecule = data
        return len(set().union(*(self.replacements(molecule, a, b) for a, b in rules)))

    def part2(self, data: Data) -> int:
        """Find the fewest replacements from `e` with a weighted grammar parser.

        Long replacement rules are split into binary rules with private symbols;
        only one of those synthetic rules carries the original replacement cost.
        Chart entries hold the minimum cost to produce a token span.
        """
        rules, molecule = data
        unary: dict[str, list[str]] = defaultdict(list)
        binary: dict[str, dict[str, list[tuple[str, int]]]] = defaultdict(
            lambda: defaultdict(list)
        )
        for index, (source, target) in enumerate(rules):
            left = TOKEN.findall(source)
            right = TOKEN.findall(target)
            if len(left) != 1:
                raise ValueError("part two requires single-element rule sources")
            if len(right) == 1:
                unary[right[0]].append(left[0])
                continue
            parent = left[0]
            for position in range(len(right) - 2):
                auxiliary = f"@{index}:{position}"
                binary[right[position]][auxiliary].append(
                    (parent, 1 if position == 0 else 0)
                )
                parent = auxiliary
            binary[right[-2]][right[-1]].append((parent, 1 if len(right) == 2 else 0))

        def close(cell: dict[str, int]) -> None:
            # Unary rules can chain or cycle; keep only cost improvements.
            pending = deque(cell)
            while pending:
                child = pending.popleft()
                for parent in unary[child]:
                    cost = cell[child] + 1
                    if cost < cell.get(parent, 10**20):
                        cell[parent] = cost
                        pending.append(parent)

        tokens = TOKEN.findall(molecule)
        size = len(tokens)
        chart: dict[tuple[int, int], dict[str, int]] = {}
        for i, token in enumerate(tokens):
            cell = {token: 0}
            close(cell)
            chart[i, i + 1] = cell
        # Each split combines previously solved, shorter spans.
        for length in range(2, size + 1):
            for start in range(size - length + 1):
                end = start + length
                cell: dict[str, int] = {}
                for split in range(start + 1, end):
                    lhs = chart.get((start, split), {})
                    rhs = chart.get((split, end), {})
                    for left, left_cost in lhs.items():
                        for right, parents in binary.get(left, {}).items():
                            if right not in rhs:
                                continue
                            for parent, cost in parents:
                                total = left_cost + rhs[right] + cost
                                if total < cell.get(parent, 10**20):
                                    cell[parent] = total
                if cell:
                    close(cell)
                    chart[start, end] = cell
        try:
            return chart[0, size]["e"]
        except KeyError as error:
            raise ValueError("molecule cannot be produced from e") from error


solution = Puzzle(year=2015, day=19, title="Medicine for Rudolph")
