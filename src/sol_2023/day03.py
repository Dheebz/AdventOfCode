"""2023 Day 3: Gear Ratios."""

from __future__ import annotations

from src.solution import Solution

Grid = list[str]


def parse_input(raw: str) -> Grid:
    """Return the schematic grid."""
    return raw.strip().splitlines()


def neighbors(r: int, c: int) -> list[tuple[int, int]]:
    """All neighbor coordinates including diagonals."""
    return [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]


def solve_part_one(grid: Grid) -> int:
    """Sum of part numbers adjacent to any symbol."""
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(rows):
        c = 0
        while c < cols:
            if not grid[r][c].isdigit():
                c += 1
                continue
            start = c
            while c < cols and grid[r][c].isdigit():
                c += 1
            value = int(grid[r][start:c])
            has_symbol = False
            for cc in range(start, c):
                for nr, nc in neighbors(r, cc):
                    if 0 <= nr < rows and 0 <= nc < cols:
                        ch = grid[nr][nc]
                        if not ch.isdigit() and ch != ".":
                            has_symbol = True
                            break
                if has_symbol:
                    break
            if has_symbol:
                total += value
    return total


def solve_part_two(grid: Grid) -> int:
    """Sum of gear ratios for gears touching exactly two numbers."""
    rows, cols = len(grid), len(grid[0])
    gear_map: dict[tuple[int, int], list[int]] = {}
    for r in range(rows):
        c = 0
        while c < cols:
            if not grid[r][c].isdigit():
                c += 1
                continue
            start = c
            while c < cols and grid[r][c].isdigit():
                c += 1
            value = int(grid[r][start:c])
            gears = set()
            for cc in range(start, c):
                for nr, nc in neighbors(r, cc):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "*":
                        gears.add((nr, nc))
            for gear in gears:
                gear_map.setdefault(gear, []).append(value)
    ratio_sum = 0
    for nums in gear_map.values():
        if len(nums) == 2:
            ratio_sum += nums[0] * nums[1]
    return ratio_sum


type Data = Grid


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=3, title="Gear Ratios")
