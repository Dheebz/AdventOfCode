"""2020 Day 23: Crab Cups."""

from src.solution import Solution


class Puzzle(Solution[tuple[int, ...]]):
    def parse(self, text: str) -> tuple[int, ...]:
        raw = text.strip()
        if not raw.isascii() or not raw.isdecimal():
            raise ValueError("expected cup labels")
        cups = tuple(map(int, raw))
        if len(cups) < 4 or set(cups) != set(range(1, len(cups) + 1)):
            raise ValueError("expected each label from 1 to the cup count once")
        return cups

    def play(self, cups: tuple[int, ...], moves: int, total: int) -> list[int]:
        """Play cup moves using a label-indexed circular linked list.

        Args:
            cups: Initial labels, ordered clockwise from the current cup.
            moves: Number of moves to perform.
            total: Final cup count, extending the labels when necessary.

        Returns:
            A list where each label indexes the label immediately clockwise.

        Raises:
            ValueError: If the requested size or move count is invalid.
        """
        if total < len(cups) or moves < 0:
            raise ValueError("invalid cup count or moves")
        # Rewiring three successor links per move avoids shifting up to a
        # million labels when inserting and removing the picked-up cups.
        following = [0] * (total + 1)
        for a, b in zip(cups, cups[1:], strict=False):
            following[a] = b
        if total > len(cups):
            following[cups[-1]] = len(cups) + 1
            for label in range(len(cups) + 1, total):
                following[label] = label + 1
            following[total] = cups[0]
        else:
            following[cups[-1]] = cups[0]
        current = cups[0]
        for _ in range(moves):
            a = following[current]
            b = following[a]
            c = following[b]
            following[current] = following[c]
            destination = current - 1 or total
            while destination in (a, b, c):
                destination = destination - 1 or total
            following[c] = following[destination]
            following[destination] = a
            current = following[current]
        return following

    def part1(self, data: tuple[int, ...]) -> str:
        following = self.play(data, 100, len(data))
        current = following[1]
        result = []
        while current != 1:
            result.append(str(current))
            current = following[current]
        return "".join(result)

    def part2(self, data: tuple[int, ...]) -> int:
        following = self.play(data, 10_000_000, 1_000_000)
        first = following[1]
        return first * following[first]


solution = Puzzle(year=2020, day=23, title="Crab Cups")
