"""2015 Day 11: Corporate Policy."""

from src.solution import Solution


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        password = text.strip()
        if (
            len(password) != 8
            or not password.isascii()
            or not password.isalpha()
            or not password.islower()
        ):
            raise ValueError("expected an eight-letter lowercase password")
        return password

    def next_password(self, password: str) -> str:
        while True:
            chars = list(password)
            for index in range(len(chars) - 1, -1, -1):
                chars[index] = chr((ord(chars[index]) - 96) % 26 + 97)
                if chars[index] != "a":
                    break
            else:
                raise ValueError("no later password of this length")
            password = "".join(chars)
            straight = any(
                ord(password[i]) + 1 == ord(password[i + 1])
                and ord(password[i]) + 2 == ord(password[i + 2])
                for i in range(len(password) - 2)
            )
            pairs: set[str] = set()
            i = 0
            while i < len(password) - 1:
                if password[i] == password[i + 1]:
                    pairs.add(password[i])
                    i += 2
                else:
                    i += 1
            if straight and len(pairs) >= 2 and not set(password) & set("iol"):
                return password

    def part1(self, data: str) -> str:
        return self.next_password(data)

    def part2(self, data: str) -> str:
        return self.next_password(self.next_password(data))


solution = Puzzle(year=2015, day=11, title="Corporate Policy")
