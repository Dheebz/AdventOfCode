"""2016 Day 16: Dragon Checksum."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        data = text.strip()
        if not data or set(data) - {"0", "1"}:
            raise ValueError("expected a nonempty binary seed")
        return data

    def checksum(self, data: str, size: int) -> str:
        bits = bytearray(ord(char) - ord("0") for char in data)
        while len(bits) < size:
            bits += b"\x00" + bytearray(1 - bit for bit in reversed(bits))
        del bits[size:]
        while len(bits) % 2 == 0 and bits:
            bits = bytearray(bits[i] == bits[i + 1] for i in range(0, len(bits), 2))
        return "".join(str(bit) for bit in bits)

    def part1(self, data: str) -> str:
        return self.checksum(data, 272)

    def part2(self, data: str) -> str:
        return self.checksum(data, 35651584)


solution = Puzzle(year=2016, day=16, title="Dragon Checksum")
