"""2025 Day 3: Lobby."""

from src.solution import Solution


class Puzzle(Solution[list[str]]):
    """Select batteries that maximize each bank's joltage."""

    def parse(self, text: str) -> list[str]:
        """Read nonempty banks of decimal battery digits."""
        banks = text.splitlines()
        if not banks or any(
            not bank or not bank.isascii() or not bank.isdecimal() for bank in banks
        ):
            raise ValueError("expected rows of battery digits")
        return banks

    def joltage(self, bank: str, count: int) -> int:
        """Select the largest ordered subsequence of exactly `count` digits."""
        if len(bank) < count:
            raise ValueError("battery bank is too short")
        remove = len(bank) - count
        stack: list[str] = []
        for digit in bank:
            # Replacing a smaller earlier digit maximizes the first differing
            # position; the removal budget keeps enough digits for the result.
            while stack and remove and stack[-1] < digit:
                stack.pop()
                remove -= 1
            stack.append(digit)
        return int("".join(stack[:count]))

    def part1(self, data: list[str]) -> int:
        """Sum each bank's best two-battery joltage."""
        return sum(self.joltage(bank, 2) for bank in data)

    def part2(self, data: list[str]) -> int:
        """Sum each bank's best twelve-battery joltage."""
        return sum(self.joltage(bank, 12) for bank in data)


solution = Puzzle(year=2025, day=3, title="Lobby")
