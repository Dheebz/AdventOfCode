"""2020 Day 25: Combo Breaker."""

from src.solution import Solution

MODULUS = 20201227


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        try:
            keys = tuple(map(int, text.splitlines()))
            if len(keys) != 2 or any(not 0 < key < MODULUS for key in keys):
                raise ValueError
            return keys[0], keys[1]
        except ValueError as error:
            raise ValueError("expected two public keys") from error

    def loop_size(self, public_key: int) -> int:
        value = 1
        for loop in range(MODULUS):
            if value == public_key:
                return loop
            value = value * 7 % MODULUS
        raise ValueError("public key is not reachable")

    def part1(self, data: tuple[int, int]) -> int:
        return pow(data[1], self.loop_size(data[0]), MODULUS)

    def part2(self, data: tuple[int, int]) -> None:
        return None


solution = Puzzle(year=2020, day=25, title="Combo Breaker")
