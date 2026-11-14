"""2017 Day 21: Fractal Art."""

from src.solution import Solution

type Pattern = tuple[str, ...]
type Data = dict[Pattern, Pattern]
START: Pattern = (".#.", "..#", "###")


def variants(pattern: Pattern) -> set[Pattern]:
    """Return all distinct rotations and reflections of a square pattern."""
    result = set()
    current = pattern
    for _ in range(4):
        result.add(current)
        result.add(tuple(row[::-1] for row in current))
        current = tuple(
            "".join(row[i] for row in reversed(current)) for i in range(len(current))
        )
    return result


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        rules = {}
        for number, line in enumerate(text.splitlines(), 1):
            try:
                left, right = line.split(" => ")
                source, target = tuple(left.split("/")), tuple(right.split("/"))
                n = len(source)
                if (
                    n not in (2, 3)
                    or len(target) != n + 1
                    or any(len(row) != n or set(row) - {".", "#"} for row in source)
                    or any(len(row) != n + 1 or set(row) - {".", "#"} for row in target)
                ):
                    raise ValueError
                for variant in variants(source):
                    if variant in rules and rules[variant] != target:
                        raise ValueError
                    rules[variant] = target
            except ValueError as error:
                raise ValueError(
                    f"line {number}: invalid or conflicting rule"
                ) from error
        return rules

    def enhance(self, data: Data, rounds: int) -> int:
        grid = START
        for _ in range(rounds):
            size = len(grid)
            block = 2 if size % 2 == 0 else 3
            output = block + 1
            rows = [list() for _ in range(size // block * output)]
            for y in range(0, size, block):
                for x in range(0, size, block):
                    pattern = tuple(row[x : x + block] for row in grid[y : y + block])
                    try:
                        transformed = data[pattern]
                    except KeyError as error:
                        raise ValueError("missing enhancement rule") from error
                    for i, row in enumerate(transformed):
                        rows[y // block * output + i].append(row)
            grid = tuple("".join(row) for row in rows)
        return sum(row.count("#") for row in grid)

    def part1(self, data: Data) -> int:
        return self.enhance(data, 5)

    def part2(self, data: Data) -> int:
        return self.enhance(data, 18)


solution = Puzzle(year=2017, day=21, title="Fractal Art")
