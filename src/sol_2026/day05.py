"""2026 Day 5: explore the fancy microwave's reachable values."""

import re

from src.solution import Solution

type Data = list[str]


def press(value: int, button: str) -> int:
    """Apply a button to the displayed nonnegative integer."""
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    return int(f"{value}{button}")


class Puzzle(Solution[Data]):
    """Find numbers reachable with the available microwave buttons."""

    def parse(self, text: str) -> Data:
        """Read and validate the bracketed button labels."""
        labels = text.split()
        if not labels or any(
            not re.fullmatch(r"\[(?:\d+|\*\d+|/[1-9]\d*|\d->\d|oct|bksp)\]", label)
            for label in labels
        ):
            raise ValueError("expected bracketed microwave buttons")
        return [label[1:-1] for label in labels]

    def part1(self, data: Data) -> int:
        """Sum all distinct values reachable in up to three presses."""
        reached = {0}
        frontier = {0}
        for _ in range(3):
            frontier = {press(value, button) for value in frontier for button in data}
            reached.update(frontier)
        return sum(reached)

    def part2(self, data: Data) -> int:
        """Sum all reachable values on the four-digit display."""
        reached = {0}
        frontier = [0]
        while frontier:
            value = frontier.pop()
            for button in data:
                result = press(value, button)
                if result <= 9999 and result not in reached:
                    reached.add(result)
                    frontier.append(result)
        return sum(reached)


solution = Puzzle(year=2026, day=5, title="Rhythmic Factory")
