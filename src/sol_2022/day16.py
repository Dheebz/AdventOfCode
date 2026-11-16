"""Proboscidea Volcanium -- Advent of Code 2022 Day 16."""

from __future__ import annotations

from collections import deque
from functools import cache

from src.solution import Solution

ValveMap = dict[str, tuple[int, list[str]]]


def compute_distances(valves: ValveMap) -> dict[str, dict[str, int]]:
    """Shortest path between all valves via BFS."""
    dist: dict[str, dict[str, int]] = {}
    for start in valves:
        queue: deque[tuple[str, int]] = deque([(start, 0)])
        seen = {start}
        dist[start] = {}
        while queue:
            node, d = queue.popleft()
            dist[start][node] = d
            for neighbor in valves[node][1]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, d + 1))
    return dist


type Data = ValveMap


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> ValveMap:
        """Parse valve flow rates and tunnels."""
        valves: ValveMap = {}
        for line in text.strip().splitlines():
            parts = line.replace(";", "").replace(",", "").split()
            name = parts[1]
            rate = int(parts[4].split("=")[1])
            neighbors = parts[9:]
            valves[name] = (rate, neighbors)
        return valves

    def part1(self, valves: ValveMap) -> int:
        """Max pressure with one actor in 30 minutes."""
        distances = compute_distances(valves)
        useful = [name for name, (rate, _) in valves.items() if rate > 0]
        bit_index = {name: i for i, name in enumerate(useful)}

        @cache
        def dfs(position: str, time_left: int, opened: int) -> int:
            best = 0
            for name in useful:
                bit = 1 << bit_index[name]
                if opened & bit:
                    continue
                travel = distances[position][name] + 1
                if travel >= time_left:
                    continue
                remaining = time_left - travel
                release = valves[name][0] * remaining
                best = max(best, release + dfs(name, remaining, opened | bit))
            return best

        return dfs("AA", 30, 0)

    def part2(self, valves: ValveMap) -> int:
        """Max pressure with elephant helper in 26 minutes."""
        distances = compute_distances(valves)
        useful = [name for name, (rate, _) in valves.items() if rate > 0]
        bit_index = {name: i for i, name in enumerate(useful)}
        best_for_mask: dict[int, int] = {}

        def dfs(position: str, time_left: int, opened: int, pressure: int) -> None:
            best_for_mask[opened] = max(best_for_mask.get(opened, 0), pressure)
            for name in useful:
                bit = 1 << bit_index[name]
                if opened & bit:
                    continue
                travel = distances[position][name] + 1
                if travel >= time_left:
                    continue
                remaining = time_left - travel
                release = valves[name][0] * remaining
                dfs(name, remaining, opened | bit, pressure + release)

        dfs("AA", 26, 0, 0)

        # The actors may work independently only when their opened-valve sets
        # are disjoint. Descending scores permit the early exits below.
        masks = list(best_for_mask.items())
        masks.sort(key=lambda kv: kv[1], reverse=True)
        best = 0
        for i, (mask1, score1) in enumerate(masks):
            if score1 * 2 < best:
                break
            for mask2, score2 in masks[i:]:
                if mask1 & mask2 == 0:
                    best = max(best, score1 + score2)
                    break
        return best


solution = Puzzle(year=2022, day=16, title="Proboscidea Volcanium")
