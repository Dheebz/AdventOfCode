"""2016 Day 17: Two Steps Forward."""

from collections import deque
from collections.abc import Iterator
from hashlib import md5

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        passcode = text.strip()
        if not passcode or not passcode.isascii() or not passcode.isalnum():
            raise ValueError("expected an ASCII alphanumeric passcode")
        return passcode

    def paths(self, data: str) -> Iterator[str]:
        """Yield vault paths shortest first, without expanding paths past the goal."""
        # The passcode hash depends on the entire path, so reaching the same
        # coordinate twice does not imply equivalent future door states.
        queue = deque([(0, 0, "")])
        while queue:
            x, y, path = queue.popleft()
            if (x, y) == (3, 3):
                yield path
                continue
            doors = md5(
                (data + path).encode("ascii"), usedforsecurity=False
            ).hexdigest()[:4]
            for door, (dx, dy, move) in zip(
                doors,
                ((0, -1, "U"), (0, 1, "D"), (-1, 0, "L"), (1, 0, "R")),
                strict=True,
            ):
                nx, ny = x + dx, y + dy
                if door in "bcdef" and 0 <= nx < 4 and 0 <= ny < 4:
                    queue.append((nx, ny, path + move))

    def part1(self, data: str) -> str:
        try:
            return next(self.paths(data))
        except StopIteration as error:
            raise ValueError("vault is unreachable") from error

    def part2(self, data: str) -> int:
        return max(map(len, self.paths(data)), default=0)


solution = Puzzle(year=2016, day=17, title="Two Steps Forward")
