"""2019 Day 22: Slam Shuffle."""

from src.solution import Solution

type Instruction = tuple[str, int]


class Puzzle(Solution[list[Instruction]]):
    def parse(self, text: str) -> list[Instruction]:
        instructions = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                if line == "deal into new stack":
                    instructions.append(("reverse", 0))
                elif line.startswith("cut "):
                    instructions.append(("cut", int(line.removeprefix("cut "))))
                elif line.startswith("deal with increment "):
                    increment = int(line.removeprefix("deal with increment "))
                    if increment <= 0:
                        raise ValueError
                    instructions.append(("increment", increment))
                else:
                    raise ValueError
            except ValueError as error:
                raise ValueError(f"line {number}: invalid shuffle") from error
        return instructions

    def coefficients(self, data: list[Instruction], size: int) -> tuple[int, int]:
        """Compose shuffles into the position mapping `(a * x + b) % size`.

        Args:
            data: Shuffle operations applied in order.
            size: Number of cards in the deck.

        Returns:
            The multiplier and offset of the combined affine mapping.
        """
        a, b = 1, 0
        for op, value in data:
            if op == "reverse":
                a, b = -a, -b - 1
            elif op == "cut":
                b -= value
            else:
                a, b = a * value, b * value
            a, b = a % size, b % size
        return a, b

    def repeated(
        self, data: list[Instruction], size: int, repeats: int
    ) -> tuple[int, int]:
        """Compose a shuffle repeatedly using binary exponentiation.

        Args:
            data: Shuffle operations applied in order.
            size: Number of cards in the deck.
            repeats: Number of times the whole shuffle is applied.

        Returns:
            The multiplier and offset of the repeated position mapping.
        """
        a, b = self.coefficients(data, size)
        result_a, result_b = 1, 0
        while repeats:
            if repeats & 1:
                result_a, result_b = a * result_a % size, (a * result_b + b) % size
            a, b = a * a % size, (a * b + b) % size
            repeats //= 2
        return result_a, result_b

    def part1(self, data: list[Instruction]) -> int:
        a, b = self.coefficients(data, 10007)
        return (a * 2019 + b) % 10007

    def part2(self, data: list[Instruction]) -> int:
        size = 119315717514047
        a, b = self.repeated(data, size, 101741582076661)
        # Invert the forward position mapping to find the card at position 2020.
        return (2020 - b) * pow(a, -1, size) % size


solution = Puzzle(year=2019, day=22, title="Slam Shuffle")
