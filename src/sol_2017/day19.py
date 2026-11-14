"""2017 Day 19: A Series of Tubes."""

from src.solution import Solution

type Coordinate = tuple[int, int]


class Puzzle(Solution[dict[Coordinate, str]]):
    def parse(self, text: str) -> dict[Coordinate, str]:
        grid = {
            (x, y): char
            for y, line in enumerate(text.splitlines())
            for x, char in enumerate(line)
            if char != " "
        }
        if not grid or any(
            not (char in "|-+" or "A" <= char <= "Z") for char in grid.values()
        ):
            raise ValueError("invalid tube diagram")
        return grid

    def follow(self, data: dict[Coordinate, str]) -> tuple[str, int]:
        starts = [x for (x, y), value in data.items() if y == 0 and value == "|"]
        if len(starts) != 1:
            raise ValueError("expected one entry at the top")
        x, y = starts[0], 0
        dx, dy = 0, 1
        letters = []
        steps = 0
        seen = set()
        while (x, y) in data:
            state = (x, y, dx, dy)
            if state in seen:
                raise ValueError("tube path loops")
            seen.add(state)
            char = data[x, y]
            steps += 1
            if char.isalpha():
                letters.append(char)
            if char == "+":
                choices = [
                    (nx, ny)
                    for nx, ny in ((-dy, dx), (dy, -dx))
                    if (x + nx, y + ny) in data
                ]
                if len(choices) != 1:
                    raise ValueError("ambiguous turn")
                dx, dy = choices[0]
            x, y = x + dx, y + dy
        return "".join(letters), steps

    def part1(self, data: dict[Coordinate, str]) -> str:
        return self.follow(data)[0]

    def part2(self, data: dict[Coordinate, str]) -> int:
        return self.follow(data)[1]


solution = Puzzle(year=2017, day=19, title="A Series of Tubes")
