"""2023 Day 6: Wait For It."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> tuple[list[int], list[int]]:
    """Parse the given input into race times and distance records.

    Args:
        raw: Raw text containing two space separated lists on separate lines.

    Returns:
        Tuple of (times, distances) lists for the recorded races.
    """
    lines = raw.strip().splitlines()
    times = [int(x) for x in lines[0].split()[1:]]
    distances = [int(x) for x in lines[1].split()[1:]]
    return times, distances


def count_ways(time: int, record: int) -> int:
    """Count how many hold durations produce a score higher than the record.

    Args:
        time: Maximum total time available for a hold.
        record: Threshold value that must be exceeded.

    Returns:
        Number of hold times whose score exceeds `record`.
    """
    # Distance rises until the midpoint, then mirrors the first half.
    midpoint = time // 2
    if midpoint * (time - midpoint) <= record:
        return 0
    low, high = 0, midpoint
    while low < high:
        hold = (low + high) // 2
        if hold * (time - hold) > record:
            high = hold
        else:
            low = hold + 1
    return time - 2 * low + 1


def solve_part_one(parsed: tuple[list[int], list[int]]) -> int:
    """Multiply the number of winning holds for each race pair.

    Args:
        parsed: Tuple of times and distances returned by `parse_input`.

    Returns:
        Product of `count_ways` for each record pair.
    """
    times, distances = parsed
    prod = 1
    for t, d in zip(times, distances, strict=False):
        prod *= count_ways(t, d)
    return prod


def solve_part_two(parsed: tuple[list[int], list[int]]) -> int:
    """Evaluate the combined race formed by concatenating the readings.

    Args:
        parsed: Tuple of times and distances returned by `parse_input`.

    Returns:
        Number of hold durations that beat the reconstructed record.
    """
    times, distances = parsed
    time = int("".join(str(t) for t in times))
    distance = int("".join(str(d) for d in distances))
    return count_ways(time, distance)


type Data = tuple[list[int], list[int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=6, title="Wait For It")
