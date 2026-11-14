"""2018 Day 18: Settlers of The North Pole."""

from src.solution import Solution

type Data = tuple[str, ...]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        grid = tuple(text.splitlines())
        if (
            not grid
            or not grid[0]
            or any(
                len(row) != len(grid[0]) or set(row) - {".", "|", "#"} for row in grid
            )
        ):
            raise ValueError("expected a rectangular acre grid")
        return grid

    def resource_after(self, data: Data, minutes: int) -> int:
        """Evolve the grid and skip complete cycles before scoring the result."""
        grid = data
        height, width = len(grid), len(grid[0])
        seen: dict[Data, int] = {}
        minute = 0
        while minute < minutes:
            if grid in seen:
                period = minute - seen[grid]
                skip = (minutes - minute) // period
                if skip:
                    minute += skip * period
                    continue
            else:
                seen[grid] = minute
            rows = []
            for y in range(height):
                row = []
                for x in range(width):
                    neighbors = [
                        grid[ny][nx]
                        for ny in range(max(0, y - 1), min(height, y + 2))
                        for nx in range(max(0, x - 1), min(width, x + 2))
                        if (nx, ny) != (x, y)
                    ]
                    current = grid[y][x]
                    if current == "." and neighbors.count("|") >= 3:
                        current = "|"
                    elif current == "|" and neighbors.count("#") >= 3:
                        current = "#"
                    elif current == "#" and not ("#" in neighbors and "|" in neighbors):
                        current = "."
                    row.append(current)
                rows.append("".join(row))
            grid = tuple(rows)
            minute += 1
        return sum(row.count("|") for row in grid) * sum(row.count("#") for row in grid)

    def part1(self, data: Data) -> int:
        return self.resource_after(data, 10)

    def part2(self, data: Data) -> int:
        return self.resource_after(data, 1000000000)


solution = Puzzle(year=2018, day=18, title="Settlers of The North Pole")
