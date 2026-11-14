"""Binary Diagnostic -- Advent of Code 2021 Day 3."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[str]:
    """Parse the diagnostic report into binary strings.

    Args:
        raw: Raw puzzle input with one binary string per line.

    Returns:
        List of binary strings.
    """
    return [line.strip() for line in raw.strip().splitlines() if line.strip()]


def most_common_bits(values: list[str]) -> str:
    """Compute the most common bit in each column.

    Args:
        values: List of binary strings of equal length.

    Returns:
        String where each character is the most common bit in its position.
    """
    length = len(values[0])
    bits = []
    for i in range(length):
        ones = sum(value[i] == "1" for value in values)
        zeros = len(values) - ones
        bits.append("1" if ones >= zeros else "0")
    return "".join(bits)


def solve_part_one(values: list[str]) -> int:
    """Compute the power consumption from the diagnostics.

    Args:
        values: List of binary diagnostic strings.

    Returns:
        Product of the gamma and epsilon rates.
    """
    gamma_bits = most_common_bits(values)
    epsilon_bits = "".join("0" if bit == "1" else "1" for bit in gamma_bits)
    return int(gamma_bits, 2) * int(epsilon_bits, 2)


def filter_rating(values: list[str], prefer_most: bool) -> int:
    """Filter the diagnostics to determine the desired rating.

    Args:
        values: List of binary diagnostic strings.
        prefer_most: Whether the winning bit is the most common one.

    Returns:
        Integer value corresponding to the remaining binary string.
    """
    candidates = values[:]
    length = len(values[0])
    for i in range(length):
        if len(candidates) == 1:
            break
        ones = sum(value[i] == "1" for value in candidates)
        zeros = len(candidates) - ones
        desired = "1" if (ones >= zeros) == prefer_most else "0"
        candidates = [value for value in candidates if value[i] == desired]
    return int(candidates[0], 2)


def solve_part_two(values: list[str]) -> int:
    """Calculate the life support rating.

    Args:
        values: List of binary diagnostic strings.

    Returns:
        Product of the oxygen generator and CO2 scrubber ratings.
    """
    oxygen = filter_rating(values, prefer_most=True)
    co2 = filter_rating(values, prefer_most=False)
    return oxygen * co2


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        """Parse the diagnostic report into binary strings."""
        return parse_input(text)

    def part1(self, data: list[str]) -> int:
        """Compute the power consumption from the diagnostics."""
        return solve_part_one(data)

    def part2(self, data: list[str]) -> int:
        """Calculate the life support rating."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=3, title="Binary Diagnostic")
