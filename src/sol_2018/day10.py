"""2018 Day 10: The Stars Align."""

import re

from src.solution import Solution

type Point = tuple[int, int, int, int]
type Pattern = tuple[str, ...]
LINE = re.compile(r"position=<\s*(-?\d+),\s*(-?\d+)> velocity=<\s*(-?\d+),\s*(-?\d+)>")
FONT: dict[Pattern, str] = {
    (
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "######",
    ): "L",
    (
        ".####.",
        "#....#",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#....#",
        ".####.",
    ): "C",
    (
        "#####.",
        "#....#",
        "#....#",
        "#....#",
        "#####.",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
    ): "P",
    (
        ".####.",
        "#....#",
        "#.....",
        "#.....",
        "#.....",
        "#..###",
        "#....#",
        "#....#",
        "#...##",
        ".###.#",
    ): "G",
    (
        "#....#",
        "#....#",
        ".#..#.",
        ".#..#.",
        "..##..",
        "..##..",
        ".#..#.",
        ".#..#.",
        "#....#",
        "#....#",
    ): "X",
    ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#", "#...#"): "H",
    ("###", ".#.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"): "I",
}


class Puzzle(Solution[list[Point]]):
    def parse(self, text: str) -> list[Point]:
        points = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid point")
            x, y, dx, dy = map(int, match.groups())
            points.append((x, y, dx, dy))
        if not points:
            raise ValueError("no points")
        return points

    def bounds(self, data: list[Point], time: int) -> tuple[int, int, int, int]:
        xs = [x + dx * time for x, _, dx, _ in data]
        ys = [y + dy * time for _, y, _, dy in data]
        return min(xs), max(xs), min(ys), max(ys)

    def message_time(self, data: list[Point]) -> int:
        def height(time: int) -> int:
            _, _, low, high = self.bounds(data, time)
            return high - low

        # The vertical span is convex: find its earliest minimum by binary search.
        high = 1
        while height(high) < height(high - 1):
            high *= 2
        low = 0
        while low < high:
            middle = (low + high) // 2
            if height(middle) <= height(middle + 1):
                high = middle
            else:
                low = middle + 1
        return low

    def image(self, data: list[Point]) -> Pattern:
        time = self.message_time(data)
        min_x, max_x, min_y, max_y = self.bounds(data, time)
        if (max_x - min_x + 1) * (max_y - min_y + 1) > 100000:
            raise ValueError("message is too large to render")
        points = {(x + dx * time, y + dy * time) for x, y, dx, dy in data}
        return tuple(
            "".join("#" if (x, y) in points else "." for x in range(min_x, max_x + 1))
            for y in range(min_y, max_y + 1)
        )

    def glyphs(self, data: list[Point]) -> list[Pattern]:
        image = self.image(data)
        columns = [any(row[x] == "#" for row in image) for x in range(len(image[0]))]
        glyphs = []
        start = 0
        while start < len(columns):
            if not columns[start]:
                start += 1
                continue
            end = start
            while end < len(columns) and columns[end]:
                end += 1
            glyphs.append(tuple(row[start:end] for row in image))
            start = end
        return glyphs

    def part1(self, data: list[Point]) -> str:
        """Decode the message using the finite set of glyphs in `FONT`.

        Raises:
            ValueError: If a rendered letter is not in the supported font.
        """
        letters = []
        for glyph in self.glyphs(data):
            if glyph not in FONT:
                raise ValueError("unrecognized message glyph")
            letters.append(FONT[glyph])
        return "".join(letters)

    def part2(self, data: list[Point]) -> int:
        return self.message_time(data)


solution = Puzzle(year=2018, day=10, title="The Stars Align")
