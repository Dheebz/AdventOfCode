"""2016 Day 2: Bathroom Security."""

from src.solution import Solution

DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        lines = text.splitlines()
        for number, line in enumerate(lines, 1):
            if not line or set(line) - DIRECTIONS.keys():
                raise ValueError(f"line {number}: expected directions U, D, L or R")
        return lines

    def code(self, data: list[str], keypad: tuple[str, ...], start: str) -> str:
        keys = {
            (x, y): value
            for y, row in enumerate(keypad)
            for x, value in enumerate(row)
            if value != " "
        }
        position = next(pos for pos, value in keys.items() if value == start)
        result = []
        for line in data:
            for direction in line:
                dx, dy = DIRECTIONS[direction]
                candidate = (position[0] + dx, position[1] + dy)
                if candidate in keys:
                    position = candidate
            result.append(keys[position])
        return "".join(result)

    def part1(self, data: list[str]) -> str:
        return self.code(data, ("123", "456", "789"), "5")

    def part2(self, data: list[str]) -> str:
        return self.code(data, ("  1  ", " 234 ", "56789", " ABC ", "  D  "), "5")


solution = Puzzle(year=2016, day=2, title="Bathroom Security")
