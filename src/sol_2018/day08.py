"""2018 Day 8: Memory Maneuver."""

from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        try:
            numbers = list(map(int, text.split()))
        except ValueError as error:
            raise ValueError("expected nonnegative integers") from error
        if not numbers or any(number < 0 for number in numbers):
            raise ValueError("expected nonnegative integers")
        return numbers

    def tree(self, data: list[int]) -> tuple[int, int]:
        position = 0

        def node() -> tuple[int, int]:
            nonlocal position
            if position + 2 > len(data):
                raise ValueError("incomplete node header")
            children, metadata_count = data[position : position + 2]
            position += 2
            descendants = [node() for _ in range(children)]
            if position + metadata_count > len(data):
                raise ValueError("incomplete metadata")
            metadata = data[position : position + metadata_count]
            position += metadata_count
            total = sum(metadata) + sum(child[0] for child in descendants)
            value = (
                sum(descendants[i - 1][1] for i in metadata if 1 <= i <= children)
                if children
                else sum(metadata)
            )
            return total, value

        result = node()
        if position != len(data):
            raise ValueError("extra tree data")
        return result

    def part1(self, data: list[int]) -> int:
        return self.tree(data)[0]

    def part2(self, data: list[int]) -> int:
        return self.tree(data)[1]


solution = Puzzle(year=2018, day=8, title="Memory Maneuver")
