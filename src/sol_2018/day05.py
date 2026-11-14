"""2018 Day 5: Alchemical Reduction."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        polymer = text.strip()
        if not polymer.isascii() or not polymer.isalpha():
            raise ValueError("expected a nonempty ASCII-letter polymer")
        return polymer

    def react(self, data: str, *, remove: str = "") -> int:
        stack: list[str] = []
        for unit in data:
            if unit.lower() == remove:
                continue
            if stack and stack[-1] != unit and stack[-1].lower() == unit.lower():
                stack.pop()
            else:
                stack.append(unit)
        return len(stack)

    def part1(self, data: str) -> int:
        return self.react(data)

    def part2(self, data: str) -> int:
        return min(self.react(data, remove=unit) for unit in set(data.lower()))


solution = Puzzle(year=2018, day=5, title="Alchemical Reduction")
