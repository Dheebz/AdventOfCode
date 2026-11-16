"""2019 Day 13: Care Package."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def arcade(
        self, data: list[int], *, free_play: bool
    ) -> tuple[dict[Coordinate, int], int]:
        computer = Computer(data)
        if free_play:
            computer.write(0, 2)
        tiles = {}
        score = 0
        ball_x = paddle_x = 0
        output: list[int] = []
        while not computer.halted:
            value = computer.run()
            if value is None:
                if computer.halted:
                    break
                if not free_play:
                    raise ValueError("arcade unexpectedly requested joystick input")
                # Move the paddle towards the ball using joystick values -1, 0, 1.
                computer.inputs.append((ball_x > paddle_x) - (ball_x < paddle_x))
                continue
            output.append(value)
            if len(output) == 3:
                x, y, tile = output
                output.clear()
                if (x, y) == (-1, 0):
                    score = tile
                else:
                    if tile not in range(5):
                        raise ValueError("invalid arcade tile")
                    tiles[x, y] = tile
                    if tile == 3:
                        paddle_x = x
                    elif tile == 4:
                        ball_x = x
        if output:
            raise ValueError("incomplete arcade output")
        return tiles, score

    def part1(self, data: list[int]) -> int:
        return sum(tile == 2 for tile in self.arcade(data, free_play=False)[0].values())

    def part2(self, data: list[int]) -> int:
        return self.arcade(data, free_play=True)[1]


solution = Puzzle(year=2019, day=13, title="Care Package")
