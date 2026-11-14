"""2020 Day 21: Allergen Assessment."""

from src.solution import Solution

type Data = list[tuple[set[str], set[str]]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        foods = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                left, right = line.removesuffix(")").split(" (contains ")
                ingredients = left.split()
                allergens = right.split(", ")
                if (
                    not line.endswith(")")
                    or not ingredients
                    or not allergens
                    or any(
                        not word.isascii() or not word.isalpha() or not word.islower()
                        for word in ingredients + allergens
                    )
                ):
                    raise ValueError
                foods.append((set(ingredients), set(allergens)))
            except ValueError as error:
                raise ValueError(f"line {number}: invalid food") from error
        return foods

    def candidates(self, data: Data) -> dict[str, set[str]]:
        """Intersect ingredient lists for foods containing each allergen."""
        result = {}
        for ingredients, allergens in data:
            for allergen in allergens:
                result[allergen] = (
                    result[allergen] & ingredients
                    if allergen in result
                    else ingredients.copy()
                )
        return result

    def part1(self, data: Data) -> int:
        unsafe = set().union(*self.candidates(data).values())
        return sum(len(ingredients - unsafe) for ingredients, _ in data)

    def part2(self, data: Data) -> str:
        candidates = self.candidates(data)
        resolved = {}
        while candidates:
            # This puzzle input is resolved by singleton elimination. A mapping
            # that needs backtracking is reported as ambiguous by this solver.
            singles = [
                (allergen, next(iter(ingredients)))
                for allergen, ingredients in candidates.items()
                if len(ingredients) == 1
            ]
            if not singles:
                raise ValueError("allergen mapping is ambiguous")
            for allergen, ingredient in singles:
                if ingredient in resolved.values():
                    raise ValueError("allergen mapping is inconsistent")
                resolved[allergen] = ingredient
                del candidates[allergen]
                for ingredients in candidates.values():
                    ingredients.discard(ingredient)
        return ",".join(resolved[name] for name in sorted(resolved))


solution = Puzzle(year=2020, day=21, title="Allergen Assessment")
