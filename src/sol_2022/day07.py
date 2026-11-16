"""No Space Left On Device -- Advent of Code 2022 Day 7."""

from __future__ import annotations

from src.solution import Solution

PathKey = tuple[str, ...]

type Data = dict[PathKey, int]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> dict[PathKey, int]:
        """Return mapping of directory path to total size of contained files."""
        cwd: list[str] = []
        sizes: dict[PathKey, int] = {}

        def add_size(amount: int) -> None:
            for i in range(len(cwd) + 1):
                key = tuple(cwd[: len(cwd) - i])
                sizes[key] = sizes.get(key, 0) + amount

        for line in text.strip().splitlines():
            if line.startswith("$ cd "):
                target = line[5:]
                if target == "/":
                    cwd = []
                elif target == "..":
                    cwd.pop()
                else:
                    cwd.append(target)
            elif line.startswith("$ ls"):
                continue
            elif line.startswith("dir "):
                continue
            else:
                size_str, _ = line.split()
                add_size(int(size_str))
        return sizes

    def part1(self, sizes: dict[PathKey, int]) -> int:
        """Sum sizes of small directories."""
        return sum(size for size in sizes.values() if size <= 100_000)

    def part2(self, sizes: dict[PathKey, int]) -> int:
        """Size of smallest directory to delete to free required space."""
        total_space = 70_000_000
        needed_free = 30_000_000
        used = sizes.get((), 0)
        need_to_delete = needed_free - (total_space - used)
        return min(size for size in sizes.values() if size >= need_to_delete)


solution = Puzzle(year=2022, day=7, title="No Space Left On Device")
