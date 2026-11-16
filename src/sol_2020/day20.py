"""2020 Day 20: Jurassic Jigsaw."""

import re
from collections import defaultdict
from math import isqrt, prod

from src.solution import Solution

type Tile = tuple[str, ...]
type Data = dict[int, Tile]
type Oriented = tuple[int, Tile, tuple[str, str, str, str]]
MONSTER = (
    "                  # ",
    "#    ##    ##    ###",
    " #  #  #  #  #  #   ",
)
MONSTER_POINTS = tuple(
    (x, y) for y, row in enumerate(MONSTER) for x, char in enumerate(row) if char == "#"
)


def orientations(tile: Tile) -> tuple[Tile, ...]:
    """Return the distinct rotations and reflections of a square tile."""
    seen = set()
    variants = []
    current = tile
    for _ in range(4):
        for candidate in (current, tuple(row[::-1] for row in current)):
            if candidate not in seen:
                seen.add(candidate)
                variants.append(candidate)
        current = tuple(
            "".join(row[x] for row in reversed(current)) for x in range(len(current))
        )
    return tuple(variants)


def edges(tile: Tile) -> tuple[str, str, str, str]:
    """Return the tile's top, right, bottom, and left edges, in that order."""
    return (
        tile[0],
        "".join(row[-1] for row in tile),
        tile[-1],
        "".join(row[0] for row in tile),
    )


def canonical(edge: str) -> str:
    """Identify an edge independently of which direction it is read."""
    return min(edge, edge[::-1])


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        tiles: Data = {}
        for number, block in enumerate(text.strip().split("\n\n"), 1):
            lines = block.splitlines()
            match = re.fullmatch(r"Tile (\d+):", lines[0]) if lines else None
            image = tuple(lines[1:])
            if (
                not match
                or len(image) < 3
                or any(len(row) != len(image) or set(row) - {".", "#"} for row in image)
            ):
                raise ValueError(f"tile {number}: invalid tile")
            tile_id = int(match[1])
            if tile_id in tiles or (
                tiles and len(image) != len(next(iter(tiles.values())))
            ):
                raise ValueError(f"tile {number}: duplicate ID or inconsistent size")
            tiles[tile_id] = image
        if not tiles or isqrt(len(tiles)) ** 2 != len(tiles):
            raise ValueError("tile count must be a nonzero square")
        return tiles

    def edge_owners(self, data: Data) -> dict[str, set[int]]:
        """Index tile IDs by edge, treating reversed edges as equivalent."""
        owners: dict[str, set[int]] = defaultdict(set)
        for tile_id, tile in data.items():
            for edge in edges(tile):
                owners[canonical(edge)].add(tile_id)
        return dict(owners)

    def part1(self, data: Data) -> int:
        owners = self.edge_owners(data)
        corners = [
            tile_id
            for tile_id, tile in data.items()
            if sum(len(owners[canonical(edge)]) == 1 for edge in edges(tile)) == 2
        ]
        if len(corners) != 4:
            raise ValueError("expected four corner tiles")
        return prod(corners)

    def assemble(self, data: Data) -> list[Oriented]:
        """Backtrack through orientations to arrange tiles in row-major order.

        Returns:
            Each tile's ID, oriented image, and ordered borders.

        Raises:
            ValueError: If no arrangement satisfies the edge constraints.
        """
        size = isqrt(len(data))
        owners = self.edge_owners(data)
        variants: list[Oriented] = [
            (tile_id, variant, edges(variant))
            for tile_id, tile in data.items()
            for variant in orientations(tile)
        ]
        by_top: dict[str, list[Oriented]] = defaultdict(list)
        by_left: dict[str, list[Oriented]] = defaultdict(list)
        for variant in variants:
            by_top[variant[2][0]].append(variant)
            by_left[variant[2][3]].append(variant)
        arranged: list[Oriented] = []
        used: set[int] = set()

        def place() -> bool:
            position = len(arranged)
            if position == len(data):
                return True
            row, col = divmod(position, size)
            top = arranged[position - size][2][2] if row else None
            left = arranged[position - 1][2][1] if col else None
            # A matching top or left edge reduces the search before checking
            # the other edge and whether the tile has already been used.
            candidates = (
                by_top[top]
                if top is not None
                else by_left[left]
                if left is not None
                else variants
            )
            for tile_id, tile, border in candidates:
                if tile_id in used or (left is not None and border[3] != left):
                    continue
                if (
                    (row > 0 and len(owners[canonical(border[0])]) == 1)
                    or (row < size - 1 and len(owners[canonical(border[2])]) == 1)
                    or (col > 0 and len(owners[canonical(border[3])]) == 1)
                    or (col < size - 1 and len(owners[canonical(border[1])]) == 1)
                ):
                    continue
                arranged.append((tile_id, tile, border))
                used.add(tile_id)
                if place():
                    return True
                used.remove(tile_id)
                arranged.pop()
            return False

        if not place():
            raise ValueError("tiles cannot be assembled")
        return arranged

    def roughness(self, image: Tile) -> int:
        """Count filled pixels not covered by monsters in a matching orientation."""
        for oriented in orientations(image):
            covered = set()
            for y in range(len(oriented) - len(MONSTER) + 1):
                for x in range(len(oriented[0]) - len(MONSTER[0]) + 1):
                    monster = {(x + dx, y + dy) for dx, dy in MONSTER_POINTS}
                    if all(oriented[my][mx] == "#" for mx, my in monster):
                        # A set prevents overlapping monsters counting pixels twice.
                        covered.update(monster)
            if covered:
                return sum(row.count("#") for row in oriented) - len(covered)
        raise ValueError("no sea monsters found")

    def part2(self, data: Data) -> int:
        arranged = self.assemble(data)
        size = isqrt(len(data))
        tile_size = len(arranged[0][1])
        image = tuple(
            "".join(arranged[row * size + col][1][inner][1:-1] for col in range(size))
            for row in range(size)
            for inner in range(1, tile_size - 1)
        )
        return self.roughness(image)


solution = Puzzle(year=2020, day=20, title="Jurassic Jigsaw")
