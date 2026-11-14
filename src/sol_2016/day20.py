"""2016 Day 20: Firewall Rules."""

from src.solution import Solution

type Data = list[tuple[int, int]]
MAX_IP = 2**32 - 1


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        ranges = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                low, high = map(int, line.split("-"))
                if not 0 <= low <= high <= MAX_IP:
                    raise ValueError
            except ValueError as error:
                raise ValueError(f"line {number}: invalid blocked range") from error
            ranges.append((low, high))
        return sorted(ranges)

    def allowed(self, data: Data, limit: int = MAX_IP) -> list[tuple[int, int]]:
        gaps = []
        start = 0
        for low, high in sorted(data):
            if low > limit:
                break
            if low > start:
                gaps.append((start, min(low - 1, limit)))
            start = max(start, high + 1)
        if start <= limit:
            gaps.append((start, limit))
        return gaps

    def part1(self, data: Data) -> int:
        gaps = self.allowed(data)
        if not gaps:
            raise ValueError("all addresses are blocked")
        return gaps[0][0]

    def part2(self, data: Data) -> int:
        return sum(high - low + 1 for low, high in self.allowed(data))


solution = Puzzle(year=2016, day=20, title="Firewall Rules")
