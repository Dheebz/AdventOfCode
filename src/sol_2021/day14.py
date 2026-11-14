"""Extended Polymerization -- Advent of Code 2021 Day 14."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> tuple[str, dict[str, str]]:
    """Parse the polymer template and pair insertion rules.

    Args:
        raw: Input text with template and rules separated by a blank line.

    Returns:
        Tuple containing the template string and rules mapping.
    """
    template_part, rules_part = raw.strip().split("\n\n")
    rules: dict[str, str] = {}
    for line in rules_part.splitlines():
        pair, insert = line.split(" -> ")
        rules[pair] = insert
    return template_part, rules


def simulate(template: str, rules: dict[str, str], steps: int) -> int:
    """Simulate polymer growth for the given number of steps.

    Args:
        template: Starting polymer string.
        rules: Pair insertion rules mapping two-character keys to new characters.
        steps: Number of iterations to apply.

    Returns:
        Difference between the most and least common element counts.
    """
    # Pair multiplicities suffice because each insertion depends only on an
    # adjacent pair; character counts avoid materializing exponential growth.
    pair_counts: dict[str, int] = {}
    char_counts: dict[str, int] = {}
    for ch in template:
        char_counts[ch] = char_counts.get(ch, 0) + 1
    for a, b in zip(template, template[1:], strict=False):
        pair = a + b
        pair_counts[pair] = pair_counts.get(pair, 0) + 1

    for _ in range(steps):
        new_pairs: dict[str, int] = {}
        for pair, count in pair_counts.items():
            if pair in rules:
                insert = rules[pair]
                char_counts[insert] = char_counts.get(insert, 0) + count
                left = pair[0] + insert
                right = insert + pair[1]
                new_pairs[left] = new_pairs.get(left, 0) + count
                new_pairs[right] = new_pairs.get(right, 0) + count
            else:
                new_pairs[pair] = new_pairs.get(pair, 0) + count
        pair_counts = new_pairs

    return max(char_counts.values()) - min(char_counts.values())


def solve_part_one(data: tuple[str, dict[str, str]]) -> int:
    """Score the polymer after 10 steps.

    Args:
        data: Template and rules parsed from the input.

    Returns:
        Character count difference after 10 steps.
    """
    template, rules = data
    return simulate(template, rules, 10)


def solve_part_two(data: tuple[str, dict[str, str]]) -> int:
    """Score the polymer after 40 steps.

    Args:
        data: Template and rules parsed from the input.

    Returns:
        Character count difference after 40 steps.
    """
    template, rules = data
    return simulate(template, rules, 40)


class Puzzle(Solution[tuple[str, dict[str, str]]]):
    def parse(self, text: str) -> tuple[str, dict[str, str]]:
        """Parse the polymer template and pair insertion rules."""
        return parse_input(text)

    def part1(self, data: tuple[str, dict[str, str]]) -> int:
        """Score the polymer after 10 steps."""
        return solve_part_one(data)

    def part2(self, data: tuple[str, dict[str, str]]) -> int:
        """Score the polymer after 40 steps."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=14, title="Extended Polymerization")
