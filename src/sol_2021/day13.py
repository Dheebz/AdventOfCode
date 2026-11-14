"""Transparent Origami -- Advent of Code 2021 Day 13."""

from __future__ import annotations

from src.solution import Solution

Point = tuple[int, int]
Fold = tuple[str, int]


def parse_input(raw: str) -> tuple[set[Point], list[Fold]]:
    """Parse the grid points and fold instructions from the input.

    Args:
        raw: Puzzle text with dots and fold lines separated by a blank line.

    Returns:
        Tuple of dot coordinates and fold instructions.
    """
    dots_part, folds_part = raw.strip().split("\n\n")
    dots: set[Point] = set()
    for line in dots_part.splitlines():
        x_str, y_str = line.split(",")
        dots.add((int(x_str), int(y_str)))
    folds: list[Fold] = []
    for line in folds_part.splitlines():
        axis, value = line.split("=")
        folds.append((axis[-1], int(value)))
    return dots, folds


def apply_fold(dots: set[Point], fold: Fold) -> set[Point]:
    """Apply a single fold instruction to the set of dots.

    Args:
        dots: Current set of dot coordinates.
        fold: Fold instruction as (axis, value).

    Returns:
        Updated set of dot coordinates after applying the fold.
    """
    axis, value = fold
    new_dots: set[Point] = set()
    for x, y in dots:
        if axis == "x" and x > value:
            x = value - (x - value)
        elif axis == "y" and y > value:
            y = value - (y - value)
        new_dots.add((x, y))
    return new_dots


def solve_part_one(data: tuple[set[Point], list[Fold]]) -> int:
    """Count visible dots after the first fold.

    Args:
        data: Parsed dots and fold instructions.

    Returns:
        Number of dots visible after the first fold.
    """
    dots, folds = data
    folded = apply_fold(dots, folds[0])
    return len(folded)


def render(dots: set[Point]) -> str:
    """Render the dots as lines of text.

    Args:
        dots: Set of coordinates to draw.

    Returns:
        Multiline string representing the grid.
    """
    max_x = max(x for x, _ in dots)
    max_y = max(y for _, y in dots)
    rows = []
    for y in range(max_y + 1):
        row = []
        for x in range(max_x + 1):
            row.append("#" if (x, y) in dots else ".")
        rows.append("".join(row))
    return "\n".join(rows)


def solve_part_two(data: tuple[set[Point], list[Fold]]) -> str:
    """Return the registration code rendered after completing all folds.

    Args:
        data: Parsed dots and fold instructions.

    Returns:
        Decoded registration message.
    """
    dots, folds = data
    for fold in folds:
        dots = apply_fold(dots, fold)
    return decode_message(render(dots))


# OCR for the common 5x6 block font used in AoC (upper-case letters)
CHAR_MAP = {
    ("#####", "#...#", "#...#", "#...#", "#####"): "O",
    (".##..", "#..#.", "#..#.", "####.", "#..#.", "#..#."): "A",
    ("###..", "#..#.", "###..", "#..#.", "#..#.", "###.."): "B",
    (".##..", "#..#.", "#....", "#....", "#..#.", ".##.."): "C",
    ("###..", "#..#.", "#..#.", "#..#.", "#..#.", "###.."): "D",
    ("####.", "#....", "###..", "#....", "#....", "####."): "E",
    ("####.", "#....", "###..", "#....", "#....", "#...."): "F",
    (".##..", "#..#.", "#....", "#.##.", "#..#.", ".###."): "G",
    ("#..#.", "#..#.", "####.", "#..#.", "#..#.", "#..#."): "H",
    ("###..", ".#...", ".#...", ".#...", ".#...", "###.."): "I",
    ("..##.", "...#.", "...#.", "...#.", "#..#.", ".##.."): "J",
    ("#..#.", "#.#..", "##...", "#.#..", "#.#..", "#..#."): "K",
    ("#....", "#....", "#....", "#....", "#....", "####."): "L",
    ("#..#.", "##.##", "#.#.#", "#..#.", "#..#.", "#..#."): "M",
    ("#..#.", "##.#.", "#.#.#", "#..##", "#..#.", "#..#."): "N",
    (".##..", "#..#.", "#..#.", "#..#.", "#..#.", ".##.."): "O",
    ("###..", "#..#.", "#..#.", "###..", "#....", "#...."): "P",
    (".##..", "#..#.", "#..#.", "#..#.", "#.##.", ".###."): "Q",
    ("###..", "#..#.", "#..#.", "###..", "#.#..", "#..#."): "R",
    (".###.", "#....", "#....", ".##..", "...#.", "###.."): "S",
    ("####.", "..#..", "..#..", "..#..", "..#..", "..#.."): "T",
    ("#..#.", "#..#.", "#..#.", "#..#.", "#..#.", ".##.."): "U",
    ("#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."): "V",
    ("#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"): "W",
    ("#..#.", "#..#.", ".##..", ".##..", "#..#.", "#..#."): "X",
    ("#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."): "Y",
    ("####.", "...#.", "..#..", ".#...", "#....", "####."): "Z",
}


def decode_message(grid: str, width: int = 5) -> str:
    """Decode a rendered grid using the AoC block font.

    Args:
        grid: Rendered grid string.
        width: Width in characters of each letter block.

    Returns:
        Decoded uppercase text or ``?`` for unknown blocks.
    """
    lines = grid.splitlines()
    if not lines:
        return ""
    text = []
    stride = width + 1
    for start in range(0, len(lines[0]), stride):
        block = tuple(line[start : start + width].ljust(width, ".") for line in lines)
        if all(set(row) == {"."} for row in block):
            continue
        text.append(CHAR_MAP.get(block, "?"))
    return "".join(text)


class Puzzle(Solution[tuple[set[Point], list[Fold]]]):
    def parse(self, text: str) -> tuple[set[Point], list[Fold]]:
        """Parse the grid points and fold instructions from the input."""
        return parse_input(text)

    def part1(self, data: tuple[set[Point], list[Fold]]) -> int:
        """Count visible dots after the first fold."""
        return solve_part_one(data)

    def part2(self, data: tuple[set[Point], list[Fold]]) -> str:
        """Return the registration code rendered after completing all folds."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=13, title="Transparent Origami")
