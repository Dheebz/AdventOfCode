"""2016 Day 18: Like a Rogue."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        row = text.strip()
        if not row or set(row) - {".", "^"}:
            raise ValueError("expected a nonempty row of safe tiles and traps")
        return row

    def safe_tiles(self, data: str, rows: int) -> int:
        """Count safe tiles using one bit per trap in each row."""
        width = len(data)
        mask = (1 << width) - 1
        traps = int(data.replace(".", "0").replace("^", "1"), 2)
        total = 0
        for _ in range(rows):
            total += width - traps.bit_count()
            # The four trap rules reduce to left XOR right; zero bits outside
            # the masked width represent the safe boundary tiles.
            traps = ((traps << 1) ^ (traps >> 1)) & mask
        return total

    def part1(self, data: str) -> int:
        return self.safe_tiles(data, 40)

    def part2(self, data: str) -> int:
        return self.safe_tiles(data, 400000)


solution = Puzzle(year=2016, day=18, title="Like a Rogue")
