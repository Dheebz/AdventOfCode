"""2020 Day 22: Crab Combat."""

from collections import deque
from itertools import islice

from src.solution import Solution

type Data = tuple[tuple[int, ...], tuple[int, ...]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        try:
            blocks = text.strip().split("\n\n")
            if len(blocks) != 2:
                raise ValueError
            decks = []
            for index, block in enumerate(blocks, 1):
                header, *cards = block.splitlines()
                values = tuple(map(int, cards))
                if (
                    header != f"Player {index}:"
                    or not values
                    or any(card <= 0 for card in values)
                ):
                    raise ValueError
                decks.append(values)
            if len(set(decks[0] + decks[1])) != len(decks[0] + decks[1]):
                raise ValueError
            return decks[0], decks[1]
        except ValueError as error:
            raise ValueError("expected two decks of distinct positive cards") from error

    def play(self, data: Data, *, recursive: bool) -> tuple[int, deque[int]]:
        """Play combat with normal or recursive rules on copies of the decks.

        Args:
            data: The two starting decks, with each top card first.
            recursive: Enable subgames and the repeated-state rule.

        Returns:
            The winning player number and that player's remaining deck.
        """
        first, second = map(deque, data)
        seen: set[Data] = set()
        while first and second:
            if recursive:
                state = (tuple(first), tuple(second))
                # Each subgame has its own history; repeating a state awards that
                # game immediately to player one, preventing infinite loops.
                if state in seen:
                    return 1, first
                seen.add(state)
            a, b = first.popleft(), second.popleft()
            if recursive and len(first) >= a and len(second) >= b:
                winner, _ = self.play(
                    (tuple(islice(first, a)), tuple(islice(second, b))), recursive=True
                )
            else:
                winner = 1 if a > b else 2
            if winner == 1:
                first.extend((a, b))
            else:
                second.extend((b, a))
        return (1, first) if first else (2, second)

    def score(self, deck: deque[int]) -> int:
        """Weight the winning deck from its bottom card upward."""
        return sum(index * card for index, card in enumerate(reversed(deck), 1))

    def part1(self, data: Data) -> int:
        return self.score(self.play(data, recursive=False)[1])

    def part2(self, data: Data) -> int:
        return self.score(self.play(data, recursive=True)[1])


solution = Puzzle(year=2020, day=22, title="Crab Combat")
