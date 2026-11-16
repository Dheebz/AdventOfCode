"""2023 Day 18: Lavaduct Lagoon."""

from __future__ import annotations

from src.solution import Solution

Instruction = tuple[str, int, str]


def parse_input(raw: str) -> list[Instruction]:
    """Return list of (dir, steps, color)."""
    instructions = []
    for line in raw.strip().splitlines():
        dir_char, steps, color = line.split()
        instructions.append((dir_char, int(steps), color.strip("()")))
    return instructions


DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def lagoon_area(instructions: list[Instruction], use_hex: bool) -> int:
    """Count filled lattice cells using the shoelace formula and Pick's theorem.

    The trench is assumed to form a closed simple polygon. Pick's theorem
    converts its area and boundary length into interior plus boundary cells.
    """
    x = y = 0
    boundary = 0
    points: list[tuple[int, int]] = [(x, y)]
    for dir_char, steps, color in instructions:
        if use_hex:
            steps = int(color[1:6], 16)
            dir_char = "RDLU"[int(color[-1])]
        dx, dy = DIRECTIONS[dir_char]
        x += dx * steps
        y += dy * steps
        boundary += steps
        points.append((x, y))

    area2 = 0
    for (x1, y1), (x2, y2) in zip(points, points[1:], strict=False):
        area2 += x1 * y2 - x2 * y1
    area = abs(area2) // 2
    return area + boundary // 2 + 1


def solve_part_one(instructions: list[Instruction]) -> int:
    """Lagoon area using direct instructions."""
    return lagoon_area(instructions, use_hex=False)


def solve_part_two(instructions: list[Instruction]) -> int:
    """Lagoon area using hex-encoded instructions."""
    return lagoon_area(instructions, use_hex=True)


type Data = list[Instruction]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=18, title="Lavaduct Lagoon")
