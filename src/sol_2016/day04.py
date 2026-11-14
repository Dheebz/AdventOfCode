"""2016 Day 4: Security Through Obscurity."""

import re
from collections import Counter

from src.solution import Solution

type Room = tuple[str, int, str]
PATTERN = re.compile(r"([a-z]+(?:-[a-z]+)*)-(\d+)\[([a-z]{5})\]")


class Puzzle(Solution[list[Room]]):
    def parse(self, text: str) -> list[Room]:
        rooms = []
        for number, line in enumerate(text.splitlines(), 1):
            match = PATTERN.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid room")
            name, sector, checksum = match.groups()
            rooms.append((name, int(sector), checksum))
        return rooms

    def real(self, room: Room) -> bool:
        name, _, checksum = room
        counts = Counter(name.replace("-", ""))
        return (
            "".join(sorted(counts, key=lambda letter: (-counts[letter], letter))[:5])
            == checksum
        )

    def decrypt(self, room: Room) -> str:
        name, sector, _ = room
        return "".join(
            " " if char == "-" else chr((ord(char) - ord("a") + sector) % 26 + ord("a"))
            for char in name
        )

    def part1(self, data: list[Room]) -> int:
        return sum(room[1] for room in data if self.real(room))

    def part2(self, data: list[Room]) -> int:
        matches = [
            room[1]
            for room in data
            if self.real(room) and self.decrypt(room) == "northpole object storage"
        ]
        if len(matches) != 1:
            raise ValueError(f"expected one north pole room, found {len(matches)}")
        return matches[0]


solution = Puzzle(year=2016, day=4, title="Security Through Obscurity")
