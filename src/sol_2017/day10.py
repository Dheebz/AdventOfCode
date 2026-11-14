"""2017 Day 10: Knot Hash."""

from functools import reduce
from operator import xor

from src.solution import Solution


def knot_round(
    numbers: list[int], lengths: list[int], position: int, skip: int
) -> tuple[int, int]:
    """Reverse circular sections in place and return the updated position and skip.

    Args:
        numbers: Circular list to mutate.
        lengths: Section lengths to reverse in order.
        position: Starting index in the circular list.
        skip: Initial increment added to the position after each reversal.

    Returns:
        Position and skip to pass into the next round.
    """
    size = len(numbers)
    for length in lengths:
        if not 0 <= length <= size:
            raise ValueError("knot length exceeds list size")
        for offset in range(length // 2):
            a = (position + offset) % size
            b = (position + length - 1 - offset) % size
            numbers[a], numbers[b] = numbers[b], numbers[a]
        position = (position + length + skip) % size
        skip += 1
    return position, skip


def knot_hash(text: str) -> str:
    """Return the 64-round Knot Hash as 32 hexadecimal characters.

    Raises:
        ValueError: If the input contains non-ASCII characters.
    """
    try:
        lengths = [*text.encode("ascii"), 17, 31, 73, 47, 23]
    except UnicodeEncodeError as error:
        raise ValueError("expected ASCII input") from error
    numbers = list(range(256))
    position = skip = 0
    for _ in range(64):
        position, skip = knot_round(numbers, lengths, position, skip)
    return "".join(f"{reduce(xor, numbers[i : i + 16]):02x}" for i in range(0, 256, 16))


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        return text.strip()

    def part1(self, data: str) -> int:
        try:
            lengths = list(map(int, data.split(",")))
        except ValueError as error:
            raise ValueError("expected comma-separated lengths") from error
        numbers = list(range(256))
        knot_round(numbers, lengths, 0, 0)
        return numbers[0] * numbers[1]

    def part2(self, data: str) -> str:
        return knot_hash(data)


solution = Puzzle(year=2017, day=10, title="Knot Hash")
