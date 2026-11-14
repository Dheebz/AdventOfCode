"""2016 Day 14: One-Time Pad."""

import re
from collections import deque
from functools import cache
from hashlib import md5
from itertools import count

from src.solution import Solution

TRIPLE = re.compile(r"(.)\1\1")


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        salt = text.strip()
        if not salt or not salt.isascii() or not salt.isalnum():
            raise ValueError("expected an ASCII alphanumeric salt")
        return salt

    def key_index(self, salt: str, *, stretching: int = 0, keys: int = 64) -> int:
        """Find the index of the requested key using a 1,000-hash lookahead.

        Args:
            salt: ASCII salt prefixed to each index before hashing.
            stretching: Additional MD5 rounds applied to each hexadecimal digest.
            keys: Number of qualifying keys to find.

        Returns:
            The index of the final qualifying key.

        Raises:
            ValueError: If stretching is negative or the requested count is zero.
        """
        if stretching < 0 or keys < 1:
            raise ValueError("stretching must be nonnegative and key count positive")

        @cache
        def digest(index: int) -> str:
            result = md5(
                f"{salt}{index}".encode("ascii"), usedforsecurity=False
            ).hexdigest()
            for _ in range(stretching):
                result = md5(result.encode("ascii"), usedforsecurity=False).hexdigest()
            return result

        # Track the next 1000 hashes containing a five-character run.
        future: dict[str, deque[int]] = {char: deque() for char in "0123456789abcdef"}

        def add(index: int) -> None:
            value = digest(index)
            for char in future:
                if char * 5 in value:
                    future[char].append(index)

        for index in range(1, 1001):
            add(index)
        found = 0
        for index in count():
            match = TRIPLE.search(digest(index))
            if match and future[match[1]]:
                found += 1
                if found == keys:
                    return index
            for entries in future.values():
                if entries and entries[0] == index + 1:
                    entries.popleft()
            add(index + 1001)
        raise AssertionError("unreachable")

    def part1(self, data: str) -> int:
        return self.key_index(data)

    def part2(self, data: str) -> int:
        return self.key_index(data, stretching=2016)


solution = Puzzle(year=2016, day=14, title="One-Time Pad")
