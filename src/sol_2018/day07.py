"""2018 Day 7: The Sum of Its Parts."""

import re

from src.solution import Solution

type Data = dict[str, set[str]]
LINE = re.compile(r"Step ([A-Z]) must be finished before step ([A-Z]) can begin\.")


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        requirements: Data = {}
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid dependency")
            before, after = match.groups()
            requirements.setdefault(before, set())
            requirements.setdefault(after, set()).add(before)
        return requirements

    def part1(self, data: Data) -> str:
        done: set[str] = set()
        result = []
        while len(done) < len(data):
            available = sorted(
                step
                for step, required in data.items()
                if step not in done and required <= done
            )
            if not available:
                raise ValueError("cyclic dependencies")
            step = available[0]
            result.append(step)
            done.add(step)
        return "".join(result)

    def duration(self, data: Data, workers: int, base: int) -> int:
        if workers < 1 or base < 0:
            raise ValueError("invalid worker count or duration")
        done: set[str] = set()
        active: dict[str, int] = {}
        now = 0
        while len(done) < len(data):
            available = sorted(
                step
                for step, required in data.items()
                if step not in done and step not in active and required <= done
            )
            for step in available[: workers - len(active)]:
                active[step] = now + base + ord(step) - ord("A") + 1
            if not active:
                raise ValueError("cyclic dependencies")
            now = min(active.values())
            finished = {step for step, end in active.items() if end == now}
            done |= finished
            for step in finished:
                del active[step]
        return now

    def part2(self, data: Data) -> int:
        return self.duration(data, 5, 60)


solution = Puzzle(year=2018, day=7, title="The Sum of Its Parts")
