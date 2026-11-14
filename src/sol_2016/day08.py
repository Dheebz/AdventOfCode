"""2016 Day 8: Two-Factor Authentication."""

import re

from src.solution import Solution

type Instruction = tuple[str, int, int]
FONT = {
    ".##.#..##..######..##..#": "A",
    "###.#..####.#..##..####.": "B",
    ".##.#..##...#...#..#.##.": "C",
    "#####...###.#...#...####": "E",
    "#####...###.#...#...#...": "F",
    ".##.#..##...#.###..#.###": "G",
    "#..##..######..##..##..#": "H",
    "..##...#...#...##..#.##.": "J",
    "#..##.#.##..#.#.#.#.#..#": "K",
    "#...#...#...#...#...####": "L",
    ".##.#..##..##..##..#.##.": "O",
    "###.#..##..####.#...#...": "P",
    "###.#..##..####.#.#.#..#": "R",
    ".####...#....##....####.": "S",
    "#..##..##..##..##..#.##.": "U",
    "#...#....#.#..#...#...#.": "Y",
    "####...#..#..#..#...####": "Z",
}


class Puzzle(Solution[list[Instruction]]):
    def parse(self, text: str) -> list[Instruction]:
        instructions = []
        for number, line in enumerate(text.splitlines(), 1):
            if match := re.fullmatch(r"rect (\d+)x(\d+)", line):
                instructions.append(("rect", int(match[1]), int(match[2])))
            elif match := re.fullmatch(r"rotate (row y|column x)=(\d+) by (\d+)", line):
                instructions.append((match[1], int(match[2]), int(match[3])))
            else:
                raise ValueError(f"line {number}: invalid screen instruction")
        return instructions

    def display(
        self, data: list[Instruction], width: int = 50, height: int = 6
    ) -> list[list[bool]]:
        screen = [[False] * width for _ in range(height)]
        for action, a, b in data:
            if action == "rect":
                if a > width or b > height:
                    raise ValueError("rectangle exceeds screen")
                for y in range(b):
                    for x in range(a):
                        screen[y][x] = True
            elif action == "row y":
                if a >= height:
                    raise ValueError("row outside screen")
                b %= width
                screen[a] = screen[a][-b:] + screen[a][:-b] if b else screen[a]
            else:
                if a >= width:
                    raise ValueError("column outside screen")
                old = [row[a] for row in screen]
                for y in range(height):
                    screen[y][a] = old[(y - b) % height]
        return screen

    def part1(self, data: list[Instruction]) -> int:
        return sum(sum(row) for row in self.display(data))

    def part2(self, data: list[Instruction]) -> str:
        screen = self.display(data)
        result = []
        for start in range(0, 50, 5):
            letter = "".join(
                "#" if screen[y][x] else "."
                for y in range(6)
                for x in range(start, start + 4)
            )
            if letter not in FONT:
                raise ValueError("unrecognized screen glyph: " + letter)
            result.append(FONT[letter])
        return "".join(result)


solution = Puzzle(year=2016, day=8, title="Two-Factor Authentication")
