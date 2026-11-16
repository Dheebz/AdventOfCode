"""2020 Day 6: Custom Customs."""

from src.solution import Solution


class Puzzle(Solution[list[list[set[str]]]]):
    def parse(self, text: str) -> list[list[set[str]]]:
        groups = []
        for group in text.strip().split("\n\n"):
            people = group.splitlines()
            if not people or any(
                not person.isascii() or not person.isalpha() or not person.islower()
                for person in people
            ):
                raise ValueError("expected groups of lowercase answers")
            groups.append([set(person) for person in people])
        return groups

    def part1(self, data: list[list[set[str]]]) -> int:
        return sum(len(set.union(*group)) for group in data)

    def part2(self, data: list[list[set[str]]]) -> int:
        return sum(len(set.intersection(*group)) for group in data)


solution = Puzzle(year=2020, day=6, title="Custom Customs")
