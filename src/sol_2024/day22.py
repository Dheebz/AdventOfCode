"""Advent of Code 2024 Day 22: Monkey Market."""

from __future__ import annotations

from collections import defaultdict
from typing import cast

from src.solution import Solution

MOD = 16777216


def parse_input(raw: str) -> list[int]:
    """Parse the list of secret seeds.

    Args:
        raw: Input with one integer per line.

    Returns:
        List of secrets.
    """
    return [int(line) for line in raw.strip().splitlines()]


def next_secret(secret: int) -> int:
    """Advance the secret by one iteration.

    Args:
        secret: Current secret value.

    Returns:
        Updated secret value modulo `MOD`.
    """
    secret = (secret ^ (secret * 64)) % MOD
    secret = (secret ^ (secret // 32)) % MOD
    secret = (secret ^ (secret * 2048)) % MOD
    return secret


def solve_part_one(secrets: list[int]) -> int:
    """Sum the secrets after 2000 iterations.

    Args:
        secrets: Initial secrets from `parse_input`.

    Returns:
        Combined total after iterating each secret 2000 times.
    """
    total = 0
    for secret in secrets:
        for _ in range(2000):
            secret = next_secret(secret)
        total += secret
    return total


def solve_part_two(secrets: list[int]) -> int:
    """Count the most valuable unique cheat sequence.

    Args:
        secrets: Initial secrets from `parse_input`.

    Returns:
        Maximum sum of fourth-price contributions over unique diff sequences.
    """
    totals: defaultdict[tuple[int, int, int, int], int] = defaultdict(int)

    for secret in secrets:
        prices = [secret % 10]
        curr = secret
        for _ in range(2000):
            curr = next_secret(curr)
            prices.append(curr % 10)

        diffs = [prices[i + 1] - prices[i] for i in range(len(prices) - 1)]
        seen_sequences: set[tuple[int, int, int, int]] = set()
        for i in range(len(diffs) - 3):
            seq = cast(tuple[int, int, int, int], tuple(diffs[i : i + 4]))
            if seq in seen_sequences:
                continue
            seen_sequences.add(seq)
            totals[seq] += prices[i + 4]

    return max(totals.values())


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_input(text)

    def part1(self, data: list[int]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[int]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=22, title="Monkey Market")
