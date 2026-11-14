"""Rock Paper Scissors -- Advent of Code 2022 Day 2."""

from __future__ import annotations

from collections.abc import Iterable

from src.solution import Solution

Shape = int  # 0=rock,1=paper,2=scissors


def score_round(us: Shape, them: Shape) -> int:
    """Compute score for a single round."""
    outcome = (us - them) % 3
    if outcome == 0:
        bonus = 3
    elif outcome == 1:
        bonus = 6
    else:
        bonus = 0
    return us + 1 + bonus


def decode_shape(code: str) -> Shape:
    """Map input code to shape."""
    return {"A": 0, "B": 1, "C": 2, "X": 0, "Y": 1, "Z": 2}[code]


type Data = list[tuple[str, str]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[tuple[str, str]]:
        """Return list of rounds as (opponent, code)."""
        rounds = []
        for line in text.strip().splitlines():
            if not line:
                continue
            left, right = line.split()
            rounds.append((left, right))
        return rounds

    def part1(self, rounds: Iterable[tuple[str, str]]) -> int:
        """Total score when second column is our shape."""
        total = 0
        for them_code, us_code in rounds:
            them = decode_shape(them_code)
            us = decode_shape(us_code)
            total += score_round(us, them)
        return total

    def part2(self, rounds: Iterable[tuple[str, str]]) -> int:
        """Total score when second column is desired outcome."""
        total = 0
        for them_code, outcome_code in rounds:
            them = decode_shape(them_code)
            desired = {"X": -1, "Y": 0, "Z": 1}[outcome_code]  # -1 lose,0 draw,1 win
            us = (them + desired) % 3
            total += score_round(us, them)
        return total


solution = Puzzle(year=2022, day=2, title="Rock Paper Scissors")
