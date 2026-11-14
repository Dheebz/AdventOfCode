"""2015 Day 16: Aunt Sue."""

from src.solution import Solution

type Data = list[tuple[int, dict[str, int]]]
REFERENCE = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        result: Data = []
        for number, line in enumerate(text.splitlines(), 1):
            try:
                prefix, fields = line.split(": ", 1)
                label, identifier = prefix.split()
                if label != "Sue":
                    raise ValueError
                properties = {}
                for field in fields.split(", "):
                    name, value = field.split(": ")
                    if name not in REFERENCE or name in properties:
                        raise ValueError
                    properties[name] = int(value)
                result.append((int(identifier), properties))
            except ValueError as error:
                raise ValueError(f"line {number}: invalid Sue") from error
        return result

    def match(self, data: Data, *, ranges: bool) -> int:
        matches = []
        for identifier, properties in data:

            def matches_property(name: str, value: int) -> bool:
                if ranges and name in {"cats", "trees"}:
                    return value > REFERENCE[name]
                if ranges and name in {"pomeranians", "goldfish"}:
                    return value < REFERENCE[name]
                return value == REFERENCE[name]

            if all(matches_property(name, value) for name, value in properties.items()):
                matches.append(identifier)
        if len(matches) != 1:
            raise ValueError(f"expected one matching Sue, found {len(matches)}")
        return matches[0]

    def part1(self, data: Data) -> int:
        return self.match(data, ranges=False)

    def part2(self, data: Data) -> int:
        return self.match(data, ranges=True)


solution = Puzzle(year=2015, day=16, title="Aunt Sue")
