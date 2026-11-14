"""Trench Map -- Advent of Code 2021 Day 20."""

from __future__ import annotations

from src.solution import Solution

Point = tuple[int, int]


def parse_input(raw: str) -> tuple[str, set[Point]]:
    """Parse the enhancement algorithm and initial lit pixels.

    Args:
        raw: Puzzle input with algorithm followed by image.

    Returns:
        Tuple of the algorithm string and set of lit pixel coordinates.
    """
    algo_part, image_part = raw.strip().split("\n\n")
    image: set[Point] = set()
    for r, line in enumerate(image_part.splitlines()):
        for c, ch in enumerate(line.strip()):
            if ch == "#":
                image.add((r, c))
    return "".join(algo_part.splitlines()), image


def enhance(algo: str, image: set[Point], steps: int) -> set[Point]:
    """Apply the image enhancement algorithm a number of times.

    Args:
        algo: 512-character algorithm string.
        image: Set of coordinates currently lit.
        steps: Number of enhancement iterations.

    Returns:
        Set of lit pixels after enhancements.
    """
    if len(algo) != 512 or set(algo) - {".", "#"}:
        raise ValueError("expected a 512-character enhancement algorithm")
    infinite_on = False
    current = image.copy()
    min_r = min((r for r, _ in image), default=0)
    max_r = max((r for r, _ in image), default=0)
    min_c = min((c for _, c in image), default=0)
    max_c = max((c for _, c in image), default=0)
    for _ in range(steps):
        new_image: set[Point] = set()
        for r in range(min_r - 1, max_r + 2):
            for c in range(min_c - 1, max_c + 2):
                index = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        nr, nc = r + dr, c + dc
                        lit = (
                            ((nr, nc) in current)
                            if (min_r <= nr <= max_r and min_c <= nc <= max_c)
                            else infinite_on
                        )
                        index = index * 2 + int(lit)
                if algo[index] == "#":
                    new_image.add((r, c))
        # The uniform infinite background maps through index 0 or 511. It may
        # toggle even though only a finite rectangle is stored explicitly.
        infinite_on = algo[511 if infinite_on else 0] == "#"
        current = new_image
        min_r -= 1
        max_r += 1
        min_c -= 1
        max_c += 1
    if infinite_on:
        raise ValueError("the resulting image contains infinitely many lit pixels")
    return current


def solve_part_one(data: tuple[str, set[Point]]) -> int:
    """Count lit pixels after two enhancements.

    Args:
        data: Parsed algorithm and initial image.

    Returns:
        Number of lit pixels after applying the algorithm twice.
    """
    algo, image = data
    result = enhance(algo, image, 2)
    return len(result)


def solve_part_two(data: tuple[str, set[Point]]) -> int:
    """Count lit pixels after fifty enhancements.

    Args:
        data: Parsed algorithm and initial image.

    Returns:
        Number of lit pixels after applying the algorithm fifty times.
    """
    algo, image = data
    result = enhance(algo, image, 50)
    return len(result)


class Puzzle(Solution[tuple[str, set[Point]]]):
    def parse(self, text: str) -> tuple[str, set[Point]]:
        """Parse the enhancement algorithm and initial lit pixels."""
        return parse_input(text)

    def part1(self, data: tuple[str, set[Point]]) -> int:
        """Count lit pixels after two enhancements."""
        return solve_part_one(data)

    def part2(self, data: tuple[str, set[Point]]) -> int:
        """Count lit pixels after fifty enhancements."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=20, title="Trench Map")
