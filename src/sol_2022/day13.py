"""Distress Signal -- Advent of Code 2022 Day 13."""

from __future__ import annotations

import ast
from functools import cmp_to_key

from src.solution import Solution

type Packet = int | list[Packet]


def compare(left: Packet, right: Packet) -> int:
    """Return -1 if left<right, 0 equal, 1 greater."""
    if isinstance(left, int) and isinstance(right, int):
        return (left > right) - (left < right)
    if isinstance(left, int):
        left = [left]
    if isinstance(right, int):
        right = [right]
    for l_item, r_item in zip(left, right, strict=False):
        res = compare(l_item, r_item)
        if res != 0:
            return res
    return (len(left) > len(right)) - (len(left) < len(right))


type Data = list[tuple[Packet, Packet]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[tuple[Packet, Packet]]:
        """Parse the text distress signal into packet pairs.

        Args:
            text: Puzzle text with packet pairs separated by blank lines.

        Returns:
            List of tuple pairs representing the left/right packet entries.
        """
        pairs: list[tuple[Packet, Packet]] = []
        for block in text.strip().split("\n\n"):
            left, right = block.splitlines()
            pairs.append((ast.literal_eval(left), ast.literal_eval(right)))
        return pairs

    def part1(self, pairs: list[tuple[Packet, Packet]]) -> int:
        """Sum the one-based indices of pairs that are already ordered.

        Args:
            pairs: Packet pairs parsed from the input.

        Returns:
            Total of indices where the left packet is less than the right.
        """
        return sum(
            i
            for i, (left, right) in enumerate(pairs, start=1)
            if compare(left, right) == -1
        )

    def part2(self, pairs: list[tuple[Packet, Packet]]) -> int:
        """Compute the decoder key after adding divider packets and sorting.

        Args:
            pairs: Packet pairs parsed from the input.

        Returns:
            Product of one-based positions of the divider packets.
        """
        packets: list[Packet] = []
        for left, right in pairs:
            packets.append(left)
            packets.append(right)
        div1: Packet = [[2]]
        div2: Packet = [[6]]
        packets.extend([div1, div2])
        packets.sort(key=cmp_to_key(compare))
        return (packets.index(div1) + 1) * (packets.index(div2) + 1)


solution = Puzzle(year=2022, day=13, title="Distress Signal")
