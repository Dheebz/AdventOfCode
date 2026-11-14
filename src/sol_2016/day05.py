"""2016 Day 5: How About a Nice Game of Chess?"""

from collections.abc import Iterator
from hashlib import md5

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        door = text.strip()
        if not door or not door.isascii() or not door.isalnum():
            raise ValueError("expected an ASCII alphanumeric door ID")
        return door

    def hashes(self, door: str) -> Iterator[bytes]:
        """Yield raw MD5 digests with five leading hexadecimal zeroes in index order."""
        prefix = door.encode("ascii")
        index = 0
        while True:
            digest = md5(
                prefix + str(index).encode("ascii"), usedforsecurity=False
            ).digest()
            # Five hex zeroes are two zero bytes and a zero high nibble.
            if digest[0] == 0 and digest[1] == 0 and digest[2] < 16:
                yield digest
            index += 1

    def part1(self, data: str) -> str:
        password = []
        for digest in self.hashes(data):
            password.append(format(digest[2], "x"))
            if len(password) == 8:
                return "".join(password)
        raise AssertionError("unreachable")

    def part2(self, data: str) -> str:
        password = [""] * 8
        for digest in self.hashes(data):
            position = digest[2]
            if position < 8 and not password[position]:
                password[position] = format(digest[3] >> 4, "x")
                if all(password):
                    return "".join(password)
        raise AssertionError("unreachable")


solution = Puzzle(year=2016, day=5, title="How About a Nice Game of Chess?")
