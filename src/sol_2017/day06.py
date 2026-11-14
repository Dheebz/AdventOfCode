"""2017 Day 6: Memory Reallocation."""

from src.solution import Solution


class Puzzle(Solution[tuple[int, ...]]):
    def parse(self, text: str) -> tuple[int, ...]:
        try:
            banks = tuple(map(int, text.split()))
        except ValueError as error:
            raise ValueError("expected nonnegative bank sizes") from error
        if not banks or any(bank < 0 for bank in banks):
            raise ValueError("expected nonnegative bank sizes")
        return banks

    def cycles(self, data: tuple[int, ...]) -> tuple[int, int]:
        banks = list(data)
        seen = {data: 0}
        step = 0
        while True:
            index = max(range(len(banks)), key=lambda i: banks[i])
            blocks, banks[index] = banks[index], 0
            quotient, remainder = divmod(blocks, len(banks))
            banks = [value + quotient for value in banks]
            for offset in range(1, remainder + 1):
                banks[(index + offset) % len(banks)] += 1
            step += 1
            state = tuple(banks)
            if state in seen:
                return step, step - seen[state]
            seen[state] = step

    def part1(self, data: tuple[int, ...]) -> int:
        return self.cycles(data)[0]

    def part2(self, data: tuple[int, ...]) -> int:
        return self.cycles(data)[1]


solution = Puzzle(year=2017, day=6, title="Memory Reallocation")
