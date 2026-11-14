"""Advent of Code 2024 Day 23: LAN Party."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> dict[str, set[str]]:
    """Parse cave connections into an undirected graph.

    Args:
        raw: Lines of the form ``node-node``.

    Returns:
        Adjacency representation of the graph.
    """
    graph: dict[str, set[str]] = {}
    for line in raw.strip().splitlines():
        a, b = line.split("-")
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)
    return graph


def solve_part_one(graph: dict[str, set[str]]) -> int:
    """Count triangles that include at least one tunnel node.

    Args:
        graph: Adjacency dictionary.

    Returns:
        Number of triangles containing a node whose name starts with ``'t'``.
    """
    triangles = 0
    nodes = sorted(graph)
    for i, a in enumerate(nodes):
        for b in nodes[i + 1 :]:
            if b not in graph[a]:
                continue
            common = graph[a].intersection(graph[b])
            for c in common:
                if b < c:  # ensure uniqueness
                    if a.startswith("t") or b.startswith("t") or c.startswith("t"):
                        triangles += 1
    return triangles


def bron_kerbosch(
    r: set[str],
    p: set[str],
    x: set[str],
    graph: dict[str, set[str]],
    best: list[set[str]],
) -> None:
    """Find the maximum clique using the Bron–Kerbosch algorithm.

    Args:
        r: Currently growing clique.
        p: Prospective nodes.
        x: Excluded nodes.
        graph: Graph adjacency map.
        best: List containing the best clique found so far.
    """
    if not p and not x:
        if len(r) > len(best[0]):
            best[0] = set(r)
        return
    if len(r) + len(p) <= len(best[0]):
        return
    # Every maximal clique includes the pivot or one of its non-neighbors;
    # branching on those candidates avoids enumerating duplicate cliques.
    u = max(p.union(x), key=lambda node: len(graph[node])) if p or x else None
    candidates = p - (graph[u] if u else set())
    for v in list(candidates):
        bron_kerbosch(
            r | {v},
            p.intersection(graph[v]),
            x.intersection(graph[v]),
            graph,
            best,
        )
        p.remove(v)
        x.add(v)


def solve_part_two(graph: dict[str, set[str]]) -> str:
    """Return alphabetical list of nodes in the largest clique.

    Args:
        graph: Graph adjacency dictionary.

    Returns:
        Comma-separated string of clique nodes.
    """
    best = [set()]
    bron_kerbosch(set(), set(graph.keys()), set(), graph, best)
    return ",".join(sorted(best[0]))


class Puzzle(Solution[dict[str, set[str]]]):
    def parse(self, text: str) -> dict[str, set[str]]:
        return parse_input(text)

    def part1(self, data: dict[str, set[str]]) -> int:
        return solve_part_one(data)

    def part2(self, data: dict[str, set[str]]) -> str:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=23, title="LAN Party")
