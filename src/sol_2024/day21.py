"""Advent of Code 2024 Day 21: Keypad Conundrum."""

from __future__ import annotations

from functools import cache

from src.solution import Solution

Key = str

NUMERIC_POS: dict[Key, tuple[int, int]] = {
    "7": (0, 0),
    "8": (0, 1),
    "9": (0, 2),
    "4": (1, 0),
    "5": (1, 1),
    "6": (1, 2),
    "1": (2, 0),
    "2": (2, 1),
    "3": (2, 2),
    "0": (3, 1),
    "A": (3, 2),
}

DIR_POS: dict[Key, tuple[int, int]] = {
    "^": (0, 1),
    "A": (0, 2),
    "<": (1, 0),
    "v": (1, 1),
    ">": (1, 2),
}


def parse_input(raw: str) -> list[str]:
    """Parse the door codes from the puzzle input.

    Args:
        raw: Input containing one code per line.

    Returns:
        List of code strings.
    """
    return raw.strip().splitlines()


def canonical_paths(
    src: Key, dst: Key, layout: dict[Key, tuple[int, int]]
) -> list[str]:
    """Return all minimal-length direction sequences between `src` and `dst`.

    Args:
        src: Starting key.
        dst: Destination key.
        layout: Map from keypad keys to coordinates.

    Returns:
        List of minimal direction strings covering the shortest distance.
    """
    from collections import deque

    start = layout[src]
    target = layout[dst]
    queue = deque([(start, "")])
    visited: dict[tuple[int, int], int] = {start: 0}
    paths: list[str] = []
    best = None
    while queue:
        (r, c), path = queue.popleft()
        if best is not None and len(path) > best:
            continue
        if (r, c) == target:
            paths.append(path)
            best = len(path)
            continue
        for ch, (dr, dc) in zip(
            "^v<>", [(-1, 0), (1, 0), (0, -1), (0, 1)], strict=False
        ):
            nr, nc = r + dr, c + dc
            if (nr, nc) not in layout.values():
                continue
            nlen = len(path) + 1
            # Equal-length routes to the same key must remain available: they
            # can have different costs when typed on the controlling keypad.
            if nlen > (visited.get((nr, nc), 1 << 30)):
                continue
            visited[(nr, nc)] = nlen
            queue.append(((nr, nc), path + ch))
    return paths


@cache
def move_cost(layout_id: str, depth: int, src: Key, dst: Key) -> int:
    """Find the minimum cost to move between keys through a chain of keypads.

    Args:
        layout_id: Either `"num"` or `"dir"` to select keypad layout.
        depth: Remaining depth of remote keypads ahead.
        src: Source key.
        dst: Destination key.

    Returns:
        Minimum number of button presses required.
    """
    layout = NUMERIC_POS if layout_id == "num" else DIR_POS
    paths = canonical_paths(src, dst, layout)
    if depth == 0:
        return min(len(p) + 1 for p in paths)  # press A
    best = 1 << 60
    for path in paths:
        # Pressing A commits this move and leaves the controlling keypad at A,
        # making successive moves independently composable.
        seq = path + "A"
        cost = sequence_cost("dir", depth - 1, seq)
        if cost < best:
            best = cost
    return best


@cache
def sequence_cost(layout_id: str, depth: int, seq: str) -> int:
    """Sum button presses required to follow a sequence of key presses.

    Args:
        layout_id: Layout identifier.
        depth: Remaining remote depth.
        seq: Sequence of keys to press.

    Returns:
        Total cost of performing the sequence.
    """
    pos = "A"
    total = 0
    for ch in seq:
        total += move_cost(layout_id, depth, pos, ch)
        pos = ch
    return total


def code_cost(code: str, depth: int) -> int:
    """Compute your required key presses to type `code`.

    Args:
        code: Numeric door code.
        depth: Number of remote directional keypads before the numeric keypad.

    Returns:
        Minimum number of button presses on your keypad to issue `code`.
    """
    total = 0
    pos = "A"
    for ch in code:
        total += move_cost("num", depth, pos, ch)
        pos = ch
    return total


def solve_part_one(codes: list[str]) -> int:
    """Sum the complexities for the original chain of robots.

    Args:
        codes: Door codes parsed from input.

    Returns:
        Sum of complexities for depth 2.
    """
    depth = 2
    total = 0
    for code in codes:
        numeric = int(code.removesuffix("A") or "0")
        total += code_cost(code, depth) * numeric
    return total


def solve_part_two(codes: list[str]) -> int:
    """Sum the complexities for the extended robot chain.

    Args:
        codes: Door codes parsed from input.

    Returns:
        Sum of complexities for depth 25.
    """
    depth = 25
    total = 0
    for code in codes:
        numeric = int(code.removesuffix("A") or "0")
        total += code_cost(code, depth) * numeric
    return total


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        return parse_input(text)

    def part1(self, data: list[str]) -> int:
        return solve_part_one(data)

    def part2(self, data: list[str]) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=21, title="Keypad Conundrum")
