"""Syntax Scoring -- Advent of Code 2021 Day 10."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[str]:
    """Return list of chunk lines."""
    return [line.strip() for line in raw.strip().splitlines() if line.strip()]


OPEN_TO_CLOSE = {"(": ")", "[": "]", "{": "}", "<": ">"}
ERROR_SCORES = {")": 3, "]": 57, "}": 1197, ">": 25137}
COMPLETE_SCORES = {")": 1, "]": 2, "}": 3, ">": 4}


def solve_part_one(lines: list[str]) -> int:
    """Total syntax error score."""
    total = 0
    for line in lines:
        stack: list[str] = []
        for ch in line:
            if ch in OPEN_TO_CLOSE:
                stack.append(ch)
            else:
                if not stack or OPEN_TO_CLOSE[stack.pop()] != ch:
                    total += ERROR_SCORES[ch]
                    break
    return total


def solve_part_two(lines: list[str]) -> int:
    """Middle completion score for incomplete lines."""
    scores: list[int] = []
    for line in lines:
        stack: list[str] = []
        corrupted = False
        for ch in line:
            if ch in OPEN_TO_CLOSE:
                stack.append(ch)
            else:
                if not stack or OPEN_TO_CLOSE[stack.pop()] != ch:
                    corrupted = True
                    break
        if corrupted:
            continue
        if not stack:
            continue
        score = 0
        while stack:
            closing = OPEN_TO_CLOSE[stack.pop()]
            score = score * 5 + COMPLETE_SCORES[closing]
        scores.append(score)
    scores.sort()
    return scores[len(scores) // 2]


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        """Return list of chunk lines."""
        return parse_input(text)

    def part1(self, data: list[str]) -> int:
        """Total syntax error score."""
        return solve_part_one(data)

    def part2(self, data: list[str]) -> int:
        """Middle completion score for incomplete lines."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=10, title="Syntax Scoring")
