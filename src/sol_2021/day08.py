"""Seven Segment Search -- Advent of Code 2021 Day 8."""

from __future__ import annotations

from src.solution import Solution

Entry = tuple[list[str], list[str]]


def parse_input(raw: str) -> list[Entry]:
    """Parse the signal patterns and output digits from the input.

    Args:
        raw: Input lines of signal patterns followed by output values.

    Returns:
        List of tuples containing pattern list and output list.
    """
    entries: list[Entry] = []
    for line in raw.strip().splitlines():
        if not line.strip():
            continue
        patterns_str, output_str = line.split(" | ")
        entries.append((patterns_str.split(), output_str.split()))
    return entries


def decode_entry(patterns: list[str], outputs: list[str]) -> int:
    """Decode a single entry by deducing the wiring mapping.

    Args:
        patterns: Ten unique signal patterns.
        outputs: Four output values to decode.

    Returns:
        Integer represented by the decoded output values.
    """
    patterns_sets = [set(p) for p in patterns]
    digits: dict[int, set[str]] = {}
    digits[1] = next(p for p in patterns_sets if len(p) == 2)
    digits[4] = next(p for p in patterns_sets if len(p) == 4)
    digits[7] = next(p for p in patterns_sets if len(p) == 3)
    digits[8] = next(p for p in patterns_sets if len(p) == 7)

    six_segments = [p for p in patterns_sets if len(p) == 6]
    five_segments = [p for p in patterns_sets if len(p) == 5]

    digits[9] = next(p for p in six_segments if digits[4] <= p)
    six_segments.remove(digits[9])
    digits[0] = next(p for p in six_segments if digits[1] <= p)
    six_segments.remove(digits[0])
    digits[6] = six_segments[0]

    digits[3] = next(p for p in five_segments if digits[1] <= p)
    five_segments.remove(digits[3])
    digits[5] = next(p for p in five_segments if p <= digits[6])
    five_segments.remove(digits[5])
    digits[2] = five_segments[0]

    mapping = {"".join(sorted(value)): digit for digit, value in digits.items()}
    decoded = int("".join(str(mapping["".join(sorted(o))]) for o in outputs))
    return decoded


def solve_part_one(entries: list[Entry]) -> int:
    """Count how many output digits have an unambiguous length.

    Args:
        entries: Parsed signal patterns and outputs.

    Returns:
        Total number of output digits with unique segment counts.
    """
    unique_lengths = {2, 3, 4, 7}
    return sum(
        1 for _, outputs in entries for value in outputs if len(value) in unique_lengths
    )


def solve_part_two(entries: list[Entry]) -> int:
    """Sum all decoded output values across entries.

    Args:
        entries: Parsed signal patterns and outputs.

    Returns:
        Sum of all decoded numbers.
    """
    return sum(decode_entry(patterns, outputs) for patterns, outputs in entries)


class Puzzle(Solution[list[Entry]]):
    def parse(self, text: str) -> list[Entry]:
        """Parse the signal patterns and output digits from the input."""
        return parse_input(text)

    def part1(self, data: list[Entry]) -> int:
        """Count how many output digits have an unambiguous length."""
        return solve_part_one(data)

    def part2(self, data: list[Entry]) -> int:
        """Sum all decoded output values across entries."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=8, title="Seven Segment Search")
