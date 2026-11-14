"""2023 Day 7: Camel Cards."""

from __future__ import annotations

from collections import Counter

from src.solution import Solution

Hand = tuple[str, int]


def parse_input(raw: str) -> list[Hand]:
    """Return list of (hand, bid)."""
    hands = []
    for line in raw.strip().splitlines():
        cards, bid = line.split()
        hands.append((cards, int(bid)))
    return hands


CARD_ORDER = "23456789TJQKA"

CARD_ORDER_JOKERS = "J23456789TQKA"


def hand_type(cards: str, use_jokers: bool) -> int:
    """Return type rank from 0 (high card) to 6 (five of a kind)."""
    counts = Counter(cards)
    if use_jokers:
        jokers = counts.pop("J", 0)
        if counts:
            # Adding all wildcards to the largest group gives the strongest
            # hand category; tie-breaking still uses the original cards.
            most_common = counts.most_common(1)[0][0]
            counts[most_common] += jokers
        else:
            counts["J"] = jokers
    groups = sorted(counts.values(), reverse=True)
    if groups[0] == 5:
        return 6
    if groups[0] == 4:
        return 5
    if groups[0] == 3 and groups[1] == 2:
        return 4
    if groups[0] == 3:
        return 3
    if groups[0] == 2 and groups[1] == 2:
        return 2
    if groups[0] == 2:
        return 1
    return 0


def hand_score(cards: str, use_jokers: bool) -> tuple[int, list[int]]:
    """Return sortable score for a hand."""
    order = CARD_ORDER_JOKERS if use_jokers else CARD_ORDER
    type_rank = hand_type(cards, use_jokers)
    tiebreak = [order.index(c) for c in cards]
    return type_rank, tiebreak


def total_winnings(hands: list[Hand], use_jokers: bool) -> int:
    """Compute total winnings given ranking mode."""
    sorted_hands = sorted(hands, key=lambda h: hand_score(h[0], use_jokers))
    total = 0
    for rank, (_, bid) in enumerate(sorted_hands, start=1):
        total += rank * bid
    return total


def solve_part_one(hands: list[Hand]) -> int:
    """Winnings without jokers."""
    return total_winnings(hands, use_jokers=False)


def solve_part_two(hands: list[Hand]) -> int:
    """Winnings with jokers wild."""
    return total_winnings(hands, use_jokers=True)


type Data = list[Hand]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=7, title="Camel Cards")
