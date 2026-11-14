"""2017 Day 7: Recursive Circus."""

import re
from collections import Counter

from src.solution import Solution

type Data = dict[str, tuple[int, tuple[str, ...]]]
LINE = re.compile(r"([a-z]+) \((\d+)\)(?: -> ([a-z]+(?:, [a-z]+)*))?")


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        programs: Data = {}
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid program")
            name, weight, children = match.groups()
            if name in programs:
                raise ValueError(f"line {number}: duplicate program")
            programs[name] = (
                int(weight),
                tuple(children.split(", ")) if children else (),
            )
        if not programs or any(
            child not in programs
            for _, children in programs.values()
            for child in children
        ):
            raise ValueError("missing program")
        return programs

    def part1(self, data: Data) -> str:
        children = [child for _, names in data.values() for child in names]
        roots = set(data) - set(children)
        if len(roots) != 1 or len(children) != len(set(children)):
            raise ValueError("expected one rooted tower")
        return roots.pop()

    def part2(self, data: Data) -> int:
        def visit(name: str, ancestors: frozenset[str]) -> tuple[int, int | None]:
            if name in ancestors:
                raise ValueError("cyclic tower")
            weight, children = data[name]
            totals = []
            for child in children:
                total, correction = visit(child, ancestors | {name})
                if correction is not None:
                    return 0, correction
                totals.append(total)
            counts = Counter(totals)
            if len(counts) > 1:
                odd = [value for value, n in counts.items() if n == 1]
                common = [value for value, n in counts.items() if n > 1]
                if len(odd) != 1 or len(common) != 1:
                    raise ValueError("ambiguous imbalance")
                child = children[totals.index(odd[0])]
                return 0, data[child][0] + common[0] - odd[0]
            return weight + sum(totals), None

        _, correction = visit(self.part1(data), frozenset())
        if correction is None:
            raise ValueError("tower is already balanced")
        return correction


solution = Puzzle(year=2017, day=7, title="Recursive Circus")
