"""2023 Day 4: Scratchcards."""

from __future__ import annotations

from src.solution import Solution

Card = tuple[set[int], set[int]]


def parse_input(raw: str) -> list[Card]:
    """Return list of (winning, have) sets."""
    cards: list[Card] = []
    for line in raw.strip().splitlines():
        _, rest = line.split(":")
        winning_str, have_str = rest.split("|")
        winning = {int(x) for x in winning_str.split()}
        have = {int(x) for x in have_str.split()}
        cards.append((winning, have))
    return cards


def solve_part_one(cards: list[Card]) -> int:
    """Score cards with powers of two for matches."""
    total = 0
    for winning, have in cards:
        matches = len(winning & have)
        if matches:
            total += 2 ** (matches - 1)
    return total


def solve_part_two(cards: list[Card]) -> int:
    """Total scratchcards after processing copy rules."""
    copies = [1] * len(cards)
    for i, (winning, have) in enumerate(cards):
        matches = len(winning & have)
        for j in range(1, matches + 1):
            if i + j < len(cards):
                copies[i + j] += copies[i]
    return sum(copies)


type Data = list[Card]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=4, title="Scratchcards")
