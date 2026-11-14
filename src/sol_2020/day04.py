"""2020 Day 4: Passport Processing."""

import re

from src.solution import Solution

type Data = list[dict[str, str]]
REQUIRED = frozenset({"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"})


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        passports = []
        for group in text.strip().split("\n\n"):
            fields = {}
            for item in group.split():
                parts = item.split(":")
                if len(parts) != 2 or not all(parts) or parts[0] in fields:
                    raise ValueError("invalid or duplicate passport field")
                fields[parts[0]] = parts[1]
            passports.append(fields)
        return passports

    def part1(self, data: Data) -> int:
        return sum(REQUIRED <= passport.keys() for passport in data)

    def valid(self, passport: dict[str, str]) -> bool:
        if not REQUIRED <= passport.keys():
            return False

        def year(name: str, low: int, high: int) -> bool:
            value = passport[name]
            return bool(re.fullmatch(r"\d{4}", value)) and low <= int(value) <= high

        height = re.fullmatch(r"(\d+)(cm|in)", passport["hgt"])
        if not height:
            return False
        amount, unit = height.groups()
        return (
            year("byr", 1920, 2002)
            and year("iyr", 2010, 2020)
            and year("eyr", 2020, 2030)
            and (
                (150 <= int(amount) <= 193)
                if unit == "cm"
                else (59 <= int(amount) <= 76)
            )
            and bool(re.fullmatch(r"#[0-9a-f]{6}", passport["hcl"]))
            and passport["ecl"] in {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}
            and bool(re.fullmatch(r"[0-9]{9}", passport["pid"]))
        )

    def part2(self, data: Data) -> int:
        return sum(self.valid(passport) for passport in data)


solution = Puzzle(year=2020, day=4, title="Passport Processing")
