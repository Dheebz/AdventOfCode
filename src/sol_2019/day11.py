"""2019 Day 11: Space Police."""

from src.sol_2019.day08 import FONT
from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution

type Coordinate = tuple[int, int]
DIRECTIONS: tuple[Coordinate, ...] = ((0, -1), (1, 0), (0, 1), (-1, 0))


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def paint(
        self, data: list[int], start: int
    ) -> tuple[dict[Coordinate, int], set[Coordinate]]:
        computer = Computer(data)
        panels = {(0, 0): start}
        painted = set()
        x = y = direction = 0
        while not computer.halted:
            computer.inputs.append(panels.get((x, y), 0))
            color = computer.run()
            if color is None:
                if computer.halted:
                    break
                raise ValueError("robot requested input before painting")
            turn = computer.run()
            if color not in (0, 1) or turn not in (0, 1):
                raise ValueError("invalid painting robot output")
            panels[x, y] = color
            painted.add((x, y))
            direction = (direction + (1 if turn else -1)) % 4
            dx, dy = DIRECTIONS[direction]
            x += dx
            y += dy
        return panels, painted

    def part1(self, data: list[int]) -> int:
        return len(self.paint(data, 0)[1])

    def part2(self, data: list[int]) -> str:
        panels, _ = self.paint(data, 1)
        white = {position for position, color in panels.items() if color == 1}
        if not white:
            raise ValueError("robot painted no registration letters")
        min_x, max_x = min(x for x, _ in white), max(x for x, _ in white)
        min_y, max_y = min(y for _, y in white), max(y for _, y in white)
        if max_y - min_y != 5:
            raise ValueError("registration letters must be six pixels tall")
        letters = []
        for x in range(min_x, max_x + 1, 5):
            glyph = tuple(
                "".join("#" if (x + dx, y) in white else "." for dx in range(4))
                for y in range(min_y, max_y + 1)
            )
            if glyph not in FONT:
                raise ValueError("unrecognized registration glyph")
            letters.append(FONT[glyph])
        return "".join(letters)


solution = Puzzle(year=2019, day=11, title="Space Police")
