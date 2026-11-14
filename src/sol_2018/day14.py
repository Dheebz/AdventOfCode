"""2018 Day 14: Chocolate Charts."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        digits = text.strip()
        if not digits or not digits.isascii() or not digits.isdecimal():
            raise ValueError("expected decimal digits")
        return digits

    def part1(self, data: str) -> str:
        target = int(data)
        recipes = bytearray([3, 7])
        first, second = 0, 1
        while len(recipes) < target + 10:
            score = recipes[first] + recipes[second]
            if score >= 10:
                recipes.append(1)
            recipes.append(score % 10)
            first = (first + recipes[first] + 1) % len(recipes)
            second = (second + recipes[second] + 1) % len(recipes)
        return "".join(map(str, recipes[target : target + 10]))

    def part2(self, data: str) -> int:
        target = bytes(int(char) for char in data)
        recipes = bytearray([3, 7])
        if target in recipes:
            return recipes.index(target)
        first, second = 0, 1
        while True:
            score = recipes[first] + recipes[second]
            for digit in (1, score % 10) if score >= 10 else (score,):
                recipes.append(digit)
                if recipes[-len(target) :] == target:
                    return len(recipes) - len(target)
            first = (first + recipes[first] + 1) % len(recipes)
            second = (second + recipes[second] + 1) % len(recipes)


solution = Puzzle(year=2018, day=14, title="Chocolate Charts")
