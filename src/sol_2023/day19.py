"""2023 Day 19: Aplenty."""

from __future__ import annotations

from src.solution import Solution

Rule = tuple[str, str, int, str]

Workflow = list[Rule]

Part = dict[str, int]

Range = dict[str, tuple[int, int]]


def parse_input(raw: str) -> tuple[dict[str, Workflow], list[Part]]:
    """Parse workflows and parts."""
    workflows_raw, parts_raw = raw.strip().split("\n\n")
    workflows: dict[str, Workflow] = {}
    for line in workflows_raw.splitlines():
        name, rest = line.split("{")
        rules_str = rest.rstrip("}")
        rules: Workflow = []
        for chunk in rules_str.split(","):
            if ":" in chunk:
                cond, target = chunk.split(":")
                if "<" in cond:
                    var, val = cond.split("<")
                    rules.append((var, "<", int(val), target))
                else:
                    var, val = cond.split(">")
                    rules.append((var, ">", int(val), target))
            else:
                rules.append(("default", "", 0, chunk))
        workflows[name] = rules

    parts: list[Part] = []
    for line in parts_raw.splitlines():
        attrs = {}
        for segment in line.strip("{}").split(","):
            key, val = segment.split("=")
            attrs[key] = int(val)
        parts.append(attrs)
    return workflows, parts


def run_part(part: Part, workflows: dict[str, Workflow]) -> str:
    """Return final destination for a part."""
    current = "in"
    while True:
        for var, op, val, target in workflows[current]:
            if var == "default":
                current = target
                break
            if op == "<" and part[var] < val or op == ">" and part[var] > val:
                current = target
                break
        if current in {"A", "R"}:
            return current


def solve_part_one(parsed: tuple[dict[str, Workflow], list[Part]]) -> int:
    """Sum of ratings for accepted parts."""
    workflows, parts = parsed
    return sum(sum(part.values()) for part in parts if run_part(part, workflows) == "A")


def count_accept(workflows: dict[str, Workflow], name: str, ranges: Range) -> int:
    """Count accepted combinations by splitting inclusive attribute ranges.

    Send the matching portion down each rule's branch; only the remainder can
    reach later rules. Accepted range volumes count combinations without
    enumerating individual parts.
    """
    if name == "A":
        total = 1
        for lo, hi in ranges.values():
            total *= hi - lo + 1
        return total
    if name == "R":
        return 0

    total = 0
    current_ranges = dict(ranges)
    for var, op, val, target in workflows[name]:
        if var == "default":
            total += count_accept(workflows, target, current_ranges)
            break
        lo, hi = current_ranges[var]
        if op == "<":
            true_range = (lo, min(hi, val - 1))
            false_range = (max(lo, val), hi)
        else:
            true_range = (max(lo, val + 1), hi)
            false_range = (lo, min(hi, val))
        if true_range[0] <= true_range[1]:
            new_ranges = dict(current_ranges)
            new_ranges[var] = true_range
            total += count_accept(workflows, target, new_ranges)
        if false_range[0] <= false_range[1]:
            current_ranges[var] = false_range
        else:
            break
    return total


def solve_part_two(parsed: tuple[dict[str, Workflow], list[Part]]) -> int:
    """Count accepted combinations across full range."""
    workflows, _ = parsed
    initial: Range = {key: (1, 4000) for key in ["x", "m", "a", "s"]}
    return count_accept(workflows, "in", initial)


type Data = tuple[dict[str, Workflow], list[Part]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=19, title="Aplenty")
