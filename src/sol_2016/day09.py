"""2016 Day 9: Explosives in Cyberspace."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        data = text.strip()
        if not data or any(char.isspace() for char in data):
            raise ValueError("expected a nonempty compressed string without whitespace")
        return data

    def length(self, data: str, *, recursive: bool) -> int:
        """Measure decompressed length without materializing repeated segments.

        When recursive is true, nested markers are interpreted only within the
        segment specified by their parent marker.
        """

        def measure(start: int, end: int) -> int:
            total = 0
            position = start
            while position < end:
                if data[position] != "(":
                    total += 1
                    position += 1
                    continue
                close = data.find(")", position + 1, end)
                if close < 0:
                    raise ValueError("unterminated compression marker")
                marker = data[position + 1 : close].split("x")
                if len(marker) != 2 or not all(
                    item.isascii() and item.isdecimal() for item in marker
                ):
                    raise ValueError("invalid compression marker")
                size, repeats = map(int, marker)
                position = close + 1
                if position + size > end:
                    raise ValueError("compression marker extends beyond input")
                total += repeats * (
                    measure(position, position + size) if recursive else size
                )
                position += size
            return total

        return measure(0, len(data))

    def part1(self, data: str) -> int:
        return self.length(data, recursive=False)

    def part2(self, data: str) -> int:
        return self.length(data, recursive=True)


solution = Puzzle(year=2016, day=9, title="Explosives in Cyberspace")
