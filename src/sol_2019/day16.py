"""2019 Day 16: Flawed Frequency Transmission."""

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        digits = text.strip()
        if not digits or not digits.isascii() or not digits.isdecimal():
            raise ValueError("expected decimal digits")
        return [int(digit) for digit in digits]

    def phase(self, data: list[int]) -> list[int]:
        """Apply one FFT phase using prefix sums for the constant pattern blocks."""
        prefix = [0]
        for digit in data:
            prefix.append(prefix[-1] + digit)
        result = []
        for i in range(len(data)):
            block = i + 1
            total = 0
            for start in range(i, len(data), 4 * block):
                total += prefix[min(start + block, len(data))] - prefix[start]
                negative = start + 2 * block
                if negative < len(data):
                    total -= prefix[min(negative + block, len(data))] - prefix[negative]
            result.append(abs(total) % 10)
        return result

    def part1(self, data: list[int]) -> str:
        digits = data.copy()
        for _ in range(100):
            digits = self.phase(digits)
        return "".join(map(str, digits[:8]))

    def part2(self, data: list[int]) -> str:
        if len(data) < 7:
            raise ValueError("message offset requires seven digits")
        offset = int("".join(map(str, data[:7])))
        size = len(data) * 10000
        if offset < size // 2 or offset + 8 > size:
            raise ValueError("message offset must be in the latter half of the signal")
        # Beyond halfway, each output depends only on its own suffix, whose
        # nonzero pattern coefficients are all one. Reverse sums avoid building
        # the unused prefix and avoid the general quadratic transformation.
        digits = [data[i % len(data)] for i in range(offset, size)]
        for _ in range(100):
            total = 0
            for i in range(len(digits) - 1, -1, -1):
                total = (total + digits[i]) % 10
                digits[i] = total
        return "".join(map(str, digits[:8]))


solution = Puzzle(year=2019, day=16, title="Flawed Frequency Transmission")
