"""Advent of Code 2024 Day 05: Print Queue."""

from __future__ import annotations

from collections import defaultdict, deque
from collections.abc import Iterable

from src.solution import Solution


def parse_input(raw: str) -> tuple[list[tuple[int, int]], list[list[int]]]:
    """Split the raw input into dependency rules and print queue updates.

    Args:
        raw: Input containing a rule section (``before|after``) separated from
             updates by a blank line.

    Returns:
        A tuple of the rule list and the list of page updates.
    """
    rules_section, updates_section = raw.strip().split("\n\n")
    rules = []
    for line in rules_section.splitlines():
        a, b = map(int, line.split("|"))
        rules.append((a, b))
    updates = [list(map(int, line.split(","))) for line in updates_section.splitlines()]
    return rules, updates


def build_edge_map(rules: Iterable[tuple[int, int]]) -> dict[int, set[int]]:
    """Build an adjacency map from dependency rules.

    Args:
        rules: Iterable of ``(before, after)`` pairs.

    Returns:
        Mapping where each key must appear before the value pages.
    """
    edge_map: dict[int, set[int]] = defaultdict(set)
    for before, after in rules:
        edge_map[before].add(after)
    return edge_map


def is_order_valid(update: list[int], edge_map: dict[int, set[int]]) -> bool:
    """Validate whether an update respects the dependency graph.

    Args:
        update: Current ordering of pages.
        edge_map: Dependency adjacency map from `build_edge_map`.

    Returns:
        True if every dependency is satisfied within `update`.
    """
    position = {page: idx for idx, page in enumerate(update)}
    for before, afters in edge_map.items():
        if before not in position:
            continue
        before_idx = position[before]
        for after in afters:
            after_idx = position.get(after)
            if after_idx is None:
                continue
            if before_idx > after_idx:
                return False
    return True


def middle_value(sequence: list[int]) -> int:
    """Return the middle page of an update in its current order.

    Args:
        sequence: Nonempty sequence of page numbers.

    Returns:
        Integer from the middle index.
    """
    return sequence[len(sequence) // 2]


def reorder(update: list[int], rules: list[tuple[int, int]]) -> list[int]:
    """Reorder an update via topological sort using the dependency rules.

    Args:
        update: Single page update to correct.
        rules: Full dependency list.

    Returns:
        Corrected ordering that satisfies dependencies.
    """
    nodes = set(update)
    adj: dict[int, set[int]] = {n: set() for n in nodes}
    indegree: dict[int, int] = {n: 0 for n in nodes}
    for before, after in rules:
        if before in nodes and after in nodes and after not in adj[before]:
            adj[before].add(after)
            indegree[after] += 1

    queue = deque(sorted(n for n in nodes if indegree[n] == 0))
    ordered: list[int] = []
    while queue:
        node = queue.popleft()
        ordered.append(node)
        for nxt in sorted(adj[node]):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return ordered


def solve_part_one(data: tuple[list[tuple[int, int]], list[list[int]]]) -> int:
    """Sum the middle page numbers of valid updates.

    Args:
        data: Tuple with dependency rules and updates from `parse_input`.

    Returns:
        Sum of median values from updates that already respect dependencies.
    """
    rules, updates = data
    edge_map = build_edge_map(rules)
    return sum(
        middle_value(update) for update in updates if is_order_valid(update, edge_map)
    )


def solve_part_two(data: tuple[list[tuple[int, int]], list[list[int]]]) -> int:
    """Count the median pages after correcting invalid updates.

    Args:
        data: Tuple from `parse_input`.

    Returns:
        Sum of medians for updates that required reordering.
    """
    rules, updates = data
    edge_map = build_edge_map(rules)
    corrected = [
        reorder(update, rules)
        for update in updates
        if not is_order_valid(update, edge_map)
    ]
    return sum(middle_value(update) for update in corrected)


class Puzzle(Solution[tuple[list[tuple[int, int]], list[list[int]]]]):
    def parse(self, text: str) -> tuple[list[tuple[int, int]], list[list[int]]]:
        return parse_input(text)

    def part1(self, data: tuple[list[tuple[int, int]], list[list[int]]]) -> int:
        return solve_part_one(data)

    def part2(self, data: tuple[list[tuple[int, int]], list[list[int]]]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=5, title="Print Queue")
