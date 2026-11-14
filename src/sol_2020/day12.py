"""2020 Day 12: Rain Risk."""

from src.solution import Solution

type Data = list[tuple[str, int]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        instructions = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                action, value = line[0], int(line[1:])
                if (
                    action not in "NSEWLRF"
                    or value < 0
                    or (action in "LR" and value % 90)
                ):
                    raise ValueError
            except (IndexError, ValueError) as error:
                raise ValueError(
                    f"line {number}: invalid navigation instruction"
                ) from error
            instructions.append((action, value))
        return instructions

    def navigate(self, data: Data, *, waypoint: bool) -> int:
        x = y = 0
        dx, dy = (10, 1) if waypoint else (1, 0)
        for action, value in data:
            if action in "NSEW":
                mx = value * ((action == "E") - (action == "W"))
                my = value * ((action == "N") - (action == "S"))
                if waypoint:
                    dx, dy = dx + mx, dy + my
                else:
                    x, y = x + mx, y + my
            elif action == "F":
                x, y = x + value * dx, y + value * dy
            else:
                turns = (value // 90 * (1 if action == "L" else -1)) % 4
                for _ in range(turns):
                    dx, dy = -dy, dx
        return abs(x) + abs(y)

    def part1(self, data: Data) -> int:
        return self.navigate(data, waypoint=False)

    def part2(self, data: Data) -> int:
        return self.navigate(data, waypoint=True)


solution = Puzzle(year=2020, day=12, title="Rain Risk")
