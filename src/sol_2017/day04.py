"""2017 Day 4: High-Entropy Passphrases."""

from src.solution import Solution


class Puzzle(Solution[list[list[str]]]):
    def parse(self, text: str) -> list[list[str]]:
        phrases = [line.split() for line in text.splitlines()]
        if any(
            not phrase
            or any(
                not word.isascii() or not word.isalpha() or not word.islower()
                for word in phrase
            )
            for phrase in phrases
        ):
            raise ValueError("expected lowercase passphrases")
        return phrases

    def part1(self, data: list[list[str]]) -> int:
        return sum(len(set(phrase)) == len(phrase) for phrase in data)

    def part2(self, data: list[list[str]]) -> int:
        return sum(
            len({"".join(sorted(word)) for word in phrase}) == len(phrase)
            for phrase in data
        )


solution = Puzzle(year=2017, day=4, title="High-Entropy Passphrases")
