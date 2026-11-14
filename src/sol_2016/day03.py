"""2016 Day 3: Squares With Three Sides."""

from src.solution import Solution

type Triangle = tuple[int, int, int]


class Puzzle(Solution[list[Triangle]]):
    def parse(self, text: str) -> list[Triangle]:
        triangles = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                sides = tuple(map(int, line.split()))
                if len(sides) != 3 or any(side <= 0 for side in sides):
                    raise ValueError
            except ValueError as error:
                raise ValueError(
                    f"line {number}: expected three positive sides"
                ) from error
            triangles.append((sides[0], sides[1], sides[2]))
        return triangles

    def valid(self, triangle: Triangle) -> bool:
        a, b, c = sorted(triangle)
        return a + b > c

    def part1(self, data: list[Triangle]) -> int:
        return sum(self.valid(triangle) for triangle in data)

    def part2(self, data: list[Triangle]) -> int:
        if len(data) % 3:
            raise ValueError("vertical triangles require groups of three rows")
        return sum(
            self.valid((data[i][column], data[i + 1][column], data[i + 2][column]))
            for i in range(0, len(data), 3)
            for column in range(3)
        )


solution = Puzzle(year=2016, day=3, title="Squares With Three Sides")
