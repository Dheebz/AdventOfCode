"""2016 Day 21: Scrambled Letters and Hash."""

import re

from src.solution import Solution

type Data = list[str]
PATTERNS = (
    r"swap position \d+ with position \d+",
    r"swap letter [a-z] with letter [a-z]",
    r"rotate (?:left|right) \d+ steps?",
    r"rotate based on position of letter [a-z]",
    r"reverse positions \d+ through \d+",
    r"move position \d+ to position \d+",
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        for number, line in enumerate(lines, 1):
            if not any(re.fullmatch(pattern, line) for pattern in PATTERNS):
                raise ValueError(f"line {number}: invalid scramble instruction")
        return lines

    def apply(self, text: str, instruction: str) -> str:
        parts = instruction.split()
        chars = list(text)
        if parts[:2] == ["swap", "position"]:
            a, b = int(parts[2]), int(parts[5])
            chars[a], chars[b] = chars[b], chars[a]
        elif parts[:2] == ["swap", "letter"]:
            a, b = chars.index(parts[2]), chars.index(parts[5])
            chars[a], chars[b] = chars[b], chars[a]
        elif parts[0] == "rotate":
            if parts[1] == "based":
                index = chars.index(parts[-1])
                amount = 1 + index + (index >= 4)
            else:
                amount = int(parts[2]) * (1 if parts[1] == "right" else -1)
            amount %= len(chars)
            chars = chars[-amount:] + chars[:-amount] if amount else chars
        elif parts[0] == "reverse":
            a, b = int(parts[2]), int(parts[4])
            chars[a : b + 1] = reversed(chars[a : b + 1])
        else:
            a, b = int(parts[2]), int(parts[5])
            chars.insert(b, chars.pop(a))
        return "".join(chars)

    def scramble(self, data: Data, text: str) -> str:
        for instruction in data:
            text = self.apply(text, instruction)
        return text

    def unscramble(self, data: Data, text: str) -> str:
        """Invert the instructions, rejecting ambiguous original passwords."""
        candidates = {text}
        for instruction in reversed(data):
            parts = instruction.split()
            next_candidates = set()
            for candidate in candidates:
                if parts[:2] == ["rotate", "based"]:
                    # This rotation need not be one-to-one for every input
                    # length. Keep all preimages until later rules resolve them.
                    for amount in range(len(candidate)):
                        possible = candidate[amount:] + candidate[:amount]
                        if self.apply(possible, instruction) == candidate:
                            next_candidates.add(possible)
                elif parts[0] == "rotate":
                    direction = "left" if parts[1] == "right" else "right"
                    next_candidates.add(
                        self.apply(candidate, f"rotate {direction} {parts[2]} steps")
                    )
                elif parts[0] == "move":
                    next_candidates.add(
                        self.apply(
                            candidate,
                            f"move position {parts[5]} to position {parts[2]}",
                        )
                    )
                else:
                    next_candidates.add(self.apply(candidate, instruction))
            candidates = next_candidates
        if len(candidates) != 1:
            raise ValueError(f"expected one original password, found {len(candidates)}")
        return candidates.pop()

    def part1(self, data: Data) -> str:
        return self.scramble(data, "abcdefgh")

    def part2(self, data: Data) -> str:
        return self.unscramble(data, "fbgdceah")


solution = Puzzle(year=2016, day=21, title="Scrambled Letters and Hash")
