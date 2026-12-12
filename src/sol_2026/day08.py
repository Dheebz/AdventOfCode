"""2026 Day 8: Word Pass."""

from math import isqrt

from src.solution import Solution

type Data = tuple[str, int, int]


def letter_at(seed: str, index: int) -> str:
    """Follow a zero-based position through reversed blocks back to the seed."""
    while index >= len(seed):
        offset = index - len(seed)
        # Before step n + 1, the preceding blocks contain n(n + 1) / 2 letters.
        n = (isqrt(8 * offset + 1) - 1) // 2
        index = 2 * n - (offset - n * (n + 1) // 2)
    return seed[index]


def password(seed: str, start: int, length: int) -> str:
    """Read a window without constructing the characters outside it."""
    return "".join(
        letter_at(seed, index) for index in range(start - 1, start - 1 + length)
    )


class Puzzle(Solution[Data]):
    """Read passwords from an implicitly extended seed."""

    def parse(self, text: str) -> Data:
        """Read the seed and the one-based password window."""
        seed_line, start_line, length_line = text.splitlines()
        if not (
            seed_line.startswith("Seed: ")
            and start_line.startswith("Password start: ")
            and length_line.startswith("Password length: ")
        ):
            raise ValueError("expected a seed, password start, and password length")
        seed = seed_line.removeprefix("Seed: ")
        start = int(start_line.removeprefix("Password start: "))
        length = int(length_line.removeprefix("Password length: "))
        if len(seed) < 2 or not seed.isalpha() or start < 1 or length < 1:
            raise ValueError(
                "expected a seed of two or more letters and a positive window"
            )
        return seed, start, length

    def part1(self, data: Data) -> str:
        """Read the password at the original position."""
        return password(*data)

    def part2(self, data: Data) -> str:
        """Read the password 100 trillion letters farther into the string."""
        seed, start, length = data
        return password(seed, start + 100_000_000_000_000, length)


solution = Puzzle(year=2026, day=8, title="Word Pass")
