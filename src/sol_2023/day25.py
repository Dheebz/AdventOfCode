"""2023 Day 25: Snowverload."""

from __future__ import annotations

import heapq

from src.solution import Solution

Graph = dict[str, set[str]]


def parse_input(raw: str) -> Graph:
    """Return undirected graph."""
    graph: Graph = {}
    for line in raw.strip().splitlines():
        left, right = line.split(": ")
        for dest in right.split():
            graph.setdefault(left, set()).add(dest)
            graph.setdefault(dest, set()).add(left)
    return graph


def stoer_wagner(graph: Graph) -> tuple[int, set[str]]:
    """Find the global minimum cut and its original-vertex partition.

    Each Stoer-Wagner phase greedily adds the most connected unused vertex.
    The last vertex defines that phase's cut; contracting the final pair
    preserves a global minimum cut for a later phase.

    Args:
        graph: Undirected graph represented by symmetric neighbor sets.

    Returns:
        Minimum cut weight and the original vertices on one side of the cut.
    """
    adjacency: dict[str, dict[str, int]] = {v: {u: 1 for u in graph[v]} for v in graph}
    groups: dict[str, set[str]] = {v: {v} for v in graph}

    best_weight = float("inf")
    best_partition: set[str] = set()

    while len(adjacency) > 1:
        used: set[str] = set()
        costs: dict[str, int] = dict.fromkeys(adjacency, 0)
        order: list[str] = []
        queue = [(0, vertex) for vertex in adjacency]
        heapq.heapify(queue)
        while len(order) < len(adjacency):
            negative, vertex = heapq.heappop(queue)
            if vertex in used or -negative != costs[vertex]:
                continue
            used.add(vertex)
            order.append(vertex)
            for neighbor, weight in adjacency[vertex].items():
                if neighbor not in used:
                    costs[neighbor] += weight
                    heapq.heappush(queue, (-costs[neighbor], neighbor))

        s, t = order[-2], order[-1]
        cut_weight = costs[t]
        if cut_weight < best_weight:
            best_weight = cut_weight
            best_partition = set(groups[t])

        # Preserve original membership while parallel edges become weights in
        # the contracted graph, so the winning cut can be reported afterwards.
        for neighbor, weight in list(adjacency[t].items()):
            if neighbor == s:
                continue
            merged = adjacency[s].get(neighbor, 0) + weight
            adjacency[s][neighbor] = merged
            adjacency[neighbor][s] = merged
        adjacency[s].pop(t, None)
        for neighbor in adjacency[t]:
            adjacency[neighbor].pop(t, None)
        groups[s].update(groups[t])
        adjacency.pop(t)
        groups.pop(t)

    return int(best_weight), best_partition


def solve_part_one(graph: Graph) -> int:
    """Product of component sizes after removing min cut of size 3."""
    weight, partition = stoer_wagner(graph)
    if weight != 3:
        raise ValueError("Unexpected cut weight")
    size_a = len(partition)
    size_b = len(graph) - size_a
    return size_a * size_b


def solve_part_two(input_data: object) -> str:
    """Return the celebratory message."""
    return "Merry Christmas!"


type Data = Graph


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> None:
        return None


solution = Puzzle(year=2023, day=25, title="Snowverload")
