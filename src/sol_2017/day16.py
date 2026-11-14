"""2017 Day 16: Permutation Promenade."""

import re

from src.solution import Solution


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        moves = text.strip().split(",")
        if any(not re.fullmatch(r"s\d+|x\d+/\d+|p[a-z]/[a-z]", move) for move in moves):
            raise ValueError("expected comma-separated dance moves")
        return moves

    def dance(self, data: list[str], programs: str, repeats: int) -> str:
        """Repeat the dance, skipping whole cycles of previously seen lineups."""
        seen = {}
        step = 0
        while step < repeats:
            if programs in seen:
                cycle = step - seen[programs]
                repeats = step + (repeats - step) % cycle
                if step == repeats:
                    break
            seen[programs] = step
            for move in data:
                if move[0] == "s":
                    amount = int(move[1:]) % len(programs)
                    programs = (
                        programs[-amount:] + programs[:-amount] if amount else programs
                    )
                else:
                    a, b = move[1:].split("/")
                    i, j = (
                        (int(a), int(b))
                        if move[0] == "x"
                        else (programs.index(a), programs.index(b))
                    )
                    chars = list(programs)
                    chars[i], chars[j] = chars[j], chars[i]
                    programs = "".join(chars)
            step += 1
        return programs

    def part1(self, data: list[str]) -> str:
        return self.dance(data, "abcdefghijklmnop", 1)

    def part2(self, data: list[str]) -> str:
        return self.dance(data, "abcdefghijklmnop", 1000000000)


solution = Puzzle(year=2017, day=16, title="Permutation Promenade")
