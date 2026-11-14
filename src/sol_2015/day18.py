"""2015 Day 18: Like a GIF For Your Yard."""

from src.solution import Solution

type Data = tuple[int, int, set[tuple[int, int]]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0]) or set(line) - {".", "#"} for line in lines
            )
        ):
            raise ValueError("expected a rectangular grid of . and #")
        return (
            len(lines[0]),
            len(lines),
            {
                (x, y)
                for y, line in enumerate(lines)
                for x, c in enumerate(line)
                if c == "#"
            },
        )

    def run(self, data: Data, steps: int, *, stuck: bool = False) -> int:
        width, height, lights = data
        lights = lights.copy()
        corners = {(0, 0), (0, height - 1), (width - 1, 0), (width - 1, height - 1)}
        if stuck:
            lights |= corners
        for _ in range(steps):
            next_lights = set()
            for y in range(height):
                for x in range(width):
                    neighbors = sum(
                        (x + dx, y + dy) in lights
                        for dx in (-1, 0, 1)
                        for dy in (-1, 0, 1)
                        if dx or dy
                    )
                    if neighbors == 3 or (neighbors == 2 and (x, y) in lights):
                        next_lights.add((x, y))
            lights = next_lights | corners if stuck else next_lights
        return len(lights)

    def part1(self, data: Data) -> int:
        return self.run(data, 100)

    def part2(self, data: Data) -> int:
        return self.run(data, 100, stuck=True)


solution = Puzzle(year=2015, day=18, title="Like a GIF For Your Yard")
