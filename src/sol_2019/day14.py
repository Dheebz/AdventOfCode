"""2019 Day 14: Space Stoichiometry."""

from collections import defaultdict

from src.solution import Solution

type Data = dict[str, tuple[int, list[tuple[str, int]]]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        reactions: Data = {}

        def component(text: str) -> tuple[str, int]:
            parts = text.split()
            if (
                len(parts) != 2
                or not parts[1].isascii()
                or not parts[1].isalpha()
                or not parts[1].isupper()
            ):
                raise ValueError("invalid chemical")
            amount = int(parts[0])
            if amount < 1:
                raise ValueError("chemical quantity must be positive")
            return parts[1], amount

        for number, line in enumerate(text.splitlines(), 1):
            try:
                left, right = line.split(" => ")
                target, amount = component(right)
                inputs = [component(item) for item in left.split(", ")]
                if target == "ORE" or target in reactions:
                    raise ValueError
                reactions[target] = (amount, inputs)
            except ValueError as error:
                raise ValueError(f"line {number}: invalid reaction") from error
        if "FUEL" not in reactions or any(
            chemical != "ORE" and chemical not in reactions
            for _, inputs in reactions.values()
            for chemical, _ in inputs
        ):
            raise ValueError("missing reaction")
        return reactions

    def ore(self, data: Data, fuel: int) -> int:
        """Calculate ORE required for the requested fuel using leftover stock.

        Args:
            data: Reaction outputs and their ingredient requirements.
            fuel: Amount of FUEL to produce.

        Returns:
            Amount of ORE consumed after rounding reactions up to whole batches.
        """
        needed: dict[str, int] = defaultdict(int, {"FUEL": fuel})
        extra: dict[str, int] = defaultdict(int)
        while True:
            chemical = next(
                (
                    name
                    for name, amount in needed.items()
                    if name != "ORE" and amount > 0
                ),
                None,
            )
            if chemical is None:
                return needed["ORE"]
            amount = needed[chemical]
            needed[chemical] = 0
            # Consume leftovers before rounding up to another whole batch.
            used = min(amount, extra[chemical])
            amount -= used
            extra[chemical] -= used
            size, ingredients = data[chemical]
            batches = (amount + size - 1) // size
            extra[chemical] += batches * size - amount
            for ingredient, quantity in ingredients:
                needed[ingredient] += batches * quantity

    def part1(self, data: Data) -> int:
        return self.ore(data, 1)

    def part2(self, data: Data) -> int:
        limit = 1000000000000
        low, high = 0, 1
        # First bracket the answer, then binary-search the monotonic ORE cost.
        while self.ore(data, high) <= limit:
            high *= 2
        while low + 1 < high:
            middle = (low + high) // 2
            if self.ore(data, middle) <= limit:
                low = middle
            else:
                high = middle
        return low


solution = Puzzle(year=2019, day=14, title="Space Stoichiometry")
