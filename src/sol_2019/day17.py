"""2019 Day 17: Set and Forget."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution

type Coordinate = tuple[int, int]
DIRECTIONS: tuple[Coordinate, ...] = ((0, -1), (1, 0), (0, 1), (-1, 0))


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def camera(self, data: list[int]) -> tuple[set[Coordinate], Coordinate, int]:
        output = Computer(data).finish()
        if any(value < 0 or value > 127 for value in output):
            raise ValueError("invalid camera output")
        return self.map_text("".join(map(chr, output)))

    def map_text(self, text: str) -> tuple[set[Coordinate], Coordinate, int]:
        scaffold = set()
        robots = []
        for y, line in enumerate(text.splitlines()):
            for x, char in enumerate(line):
                if char in "#^>v<":
                    scaffold.add((x, y))
                if char in "^>v<":
                    robots.append(((x, y), "^>v<".index(char)))
                elif char not in ".#":
                    raise ValueError("invalid scaffold map")
        if len(robots) != 1:
            raise ValueError("expected one scaffold robot")
        return scaffold, robots[0][0], robots[0][1]

    def alignment(self, scaffold: set[Coordinate]) -> int:
        return sum(
            x * y
            for x, y in scaffold
            if all((x + dx, y + dy) in scaffold for dx, dy in DIRECTIONS)
        )

    def path(
        self, scaffold: set[Coordinate], position: Coordinate, direction: int
    ) -> tuple[str, ...]:
        """Trace the input's unambiguous turn-and-forward scaffold route.

        Raises:
            ValueError: If a turn is ambiguous or the route misses scaffold.
        """
        visited = {position}
        path = []
        while True:
            options = []
            for turn, delta in (("L", -1), ("R", 1)):
                facing = (direction + delta) % 4
                dx, dy = DIRECTIONS[facing]
                if (position[0] + dx, position[1] + dy) in scaffold:
                    options.append((turn, facing))
            if not options:
                break
            if len(options) != 1:
                raise ValueError("ambiguous scaffold turn")
            turn, direction = options[0]
            dx, dy = DIRECTIONS[direction]
            steps = 0
            while (position[0] + dx, position[1] + dy) in scaffold:
                position = (position[0] + dx, position[1] + dy)
                visited.add(position)
                steps += 1
            path.extend((turn, str(steps)))
        if visited != scaffold:
            raise ValueError("movement path does not cover the scaffold")
        return tuple(path)

    def compress(self, path: tuple[str, ...]) -> tuple[str, str, str, str]:
        """Find a main routine and three functions within the 20-character limits."""

        def search(
            remaining: tuple[str, ...],
            functions: tuple[tuple[str, ...], ...],
            main: tuple[str, ...],
        ) -> tuple[str, str, str, str] | None:
            if len(",".join(main)) > 20:
                return None
            if not remaining:
                if not functions:
                    return None
                # The robot expects three function definitions, even when the
                # main routine uses fewer than three distinct functions.
                padded = (functions + (functions[0],) * 3)[:3]
                return (
                    ",".join(main),
                    ",".join(padded[0]),
                    ",".join(padded[1]),
                    ",".join(padded[2]),
                )
            for i, function in enumerate(functions):
                if remaining[: len(function)] == function:
                    result = search(
                        remaining[len(function) :], functions, (*main, "ABC"[i])
                    )
                    if result:
                        return result
            if len(functions) < 3:
                for size in range(2, len(remaining) + 1, 2):
                    function = remaining[:size]
                    if len(",".join(function)) > 20:
                        break
                    result = search(
                        remaining[size:],
                        (*functions, function),
                        (*main, "ABC"[len(functions)]),
                    )
                    if result:
                        return result
            return None

        result = search(path, (), ())
        if result is None:
            raise ValueError("movement path cannot be compressed")
        return result

    def part1(self, data: list[int]) -> int:
        return self.alignment(self.camera(data)[0])

    def part2(self, data: list[int]) -> int:
        scaffold, position, direction = self.camera(data)
        routines = self.compress(self.path(scaffold, position, direction))
        computer = Computer(data, map(ord, "\n".join((*routines, "n", ""))))
        computer.write(0, 2)
        output = computer.finish()
        if not output or output[-1] <= 255:
            raise ValueError("vacuum robot did not report collected dust")
        return output[-1]


solution = Puzzle(year=2019, day=17, title="Set and Forget")
