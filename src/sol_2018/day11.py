"""2018 Day 11: Chronal Charge."""

from src.solution import Solution


class Puzzle(Solution[int]):
    def parse(self, text: str) -> int:
        try:
            return int(text.strip())
        except ValueError as error:
            raise ValueError("expected a grid serial number") from error

    def table(self, serial: int, size: int = 300) -> list[list[int]]:
        """Build a one-based summed-area table with a zero border."""
        table = [[0] * (size + 1) for _ in range(size + 1)]
        for y in range(1, size + 1):
            running = 0
            for x in range(1, size + 1):
                rack = x + 10
                power = ((rack * y + serial) * rack // 100) % 10 - 5
                running += power
                table[y][x] = table[y - 1][x] + running
        return table

    def best(self, serial: int, sizes: range) -> tuple[int, int, int]:
        table = self.table(serial)
        best_power = None
        best = (0, 0, 0)
        for size in sizes:
            for y in range(1, 302 - size):
                bottom, top = table[y + size - 1], table[y - 1]
                for x in range(1, 302 - size):
                    right = x + size - 1
                    # Inclusion-exclusion obtains any square sum in constant time.
                    power = bottom[right] - top[right] - bottom[x - 1] + top[x - 1]
                    if best_power is None or power > best_power:
                        best_power, best = power, (x, y, size)
        return best

    def part1(self, data: int) -> str:
        x, y, _ = self.best(data, range(3, 4))
        return f"{x},{y}"

    def part2(self, data: int) -> str:
        x, y, size = self.best(data, range(1, 301))
        return f"{x},{y},{size}"


solution = Puzzle(year=2018, day=11, title="Chronal Charge")
