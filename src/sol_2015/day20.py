"""2015 Day 20: Infinite Elves and Infinite Houses."""

from src.solution import Solution


class Puzzle(Solution[int]):
    def parse(self, text: str) -> int:
        try:
            target = int(text.strip())
        except ValueError as error:
            raise ValueError("expected a positive present target") from error
        if target <= 0:
            raise ValueError("expected a positive present target")
        return target

    def first_house(
        self, target: int, multiplier: int, limit: int | None = None
    ) -> int:
        """Find the first qualifying house by accumulating each elf's deliveries."""
        # The elf numbered `bound` delivers at least target presents to its own
        # house under the puzzle's positive visit limit, so no more space is needed.
        bound = (target + multiplier - 1) // multiplier
        presents = [0] * (bound + 1)
        for elf in range(1, bound + 1):
            stop = min(bound, elf * limit) if limit is not None else bound
            for house in range(elf, stop + 1, elf):
                presents[house] += multiplier * elf
        return next(house for house in range(1, bound + 1) if presents[house] >= target)

    def part1(self, data: int) -> int:
        return self.first_house(data, 10)

    def part2(self, data: int) -> int:
        return self.first_house(data, 11, 50)


solution = Puzzle(year=2015, day=20, title="Infinite Elves and Infinite Houses")
