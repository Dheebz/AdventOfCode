"""Pyroclastic Flow -- Advent of Code 2022 Day 17."""

from __future__ import annotations

from src.solution import Solution

Point = tuple[int, int]

SHAPES: list[list[Point]] = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],  # horizontal line
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],  # plus
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],  # reverse L
    [(0, 0), (0, 1), (0, 2), (0, 3)],  # vertical line
    [(0, 0), (1, 0), (0, 1), (1, 1)],  # square
]


def simulate(jets: str, total_rocks: int) -> int:
    """Simulate falling rocks and skip repeated states to reach the target.

    The simulation retains only the top 50 rows and uses column heights as its
    cycle signature. This is an input-specific shortcut, not a proof that deep
    cavities or overhangs cannot affect later rocks for arbitrary jet patterns.

    Args:
        jets: Cyclic sequence of left and right pushes.
        total_rocks: Number of settled rocks to simulate.

    Returns:
        Tower height after all requested rocks have settled.

    """
    occupied: set[Point] = {(x, -1) for x in range(7)}
    jet_idx = 0
    max_y = -1
    added_height = 0
    seen = {}
    rock = 0

    while rock < total_rocks:
        shape = SHAPES[rock % len(SHAPES)]
        x = 2
        y = max_y + 4

        while True:
            # Jet push
            dx = 1 if jets[jet_idx] == ">" else -1
            jet_idx = (jet_idx + 1) % len(jets)
            if all(
                0 <= x + dx + px < 7 and (x + dx + px, y + py) not in occupied
                for px, py in shape
            ):
                x += dx
            # Fall
            if all((x + px, y + py - 1) not in occupied for px, py in shape):
                y -= 1
            else:
                for px, py in shape:
                    occupied.add((x + px, y + py))
                    max_y = max(max_y, y + py)
                break

        rock += 1

        # This fixed-depth cutoff assumes discarded cavities cannot be reached.
        cutoff = max_y - 50
        occupied = {pt for pt in occupied if pt[1] >= cutoff}

        # Matching shape, jet position, and column heights suggests a cycle;
        # the retained geometry is not fully represented in this signature.
        top_profile = []
        for col in range(7):
            col_heights = [y for (cx, y) in occupied if cx == col]
            top = max(col_heights) if col_heights else -1
            top_profile.append(max_y - top)
        state = (rock % len(SHAPES), jet_idx, tuple(top_profile))
        if state in seen and rock < total_rocks:
            prev_rock, prev_height = seen[state]
            cycle_rocks = rock - prev_rock
            cycle_height = max_y - prev_height
            remaining = total_rocks - rock
            cycles = remaining // cycle_rocks
            if cycles:
                added_height += cycles * cycle_height
                rock += cycles * cycle_rocks
        else:
            seen[state] = (rock, max_y)

    return added_height + max_y + 1


type Data = str


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> str:
        """Return jet pattern."""
        return text.strip()

    def part1(self, jets: str) -> int:
        """Height after 2022 rocks."""
        return simulate(jets, 2022)

    def part2(self, jets: str) -> int:
        """Height after 1 trillion rocks."""
        return simulate(jets, 1_000_000_000_000)


solution = Puzzle(year=2022, day=17, title="Pyroclastic Flow")
