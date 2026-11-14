"""2018 Day 4: Repose Record."""

import re
from collections import Counter, defaultdict
from datetime import datetime

from src.solution import Solution

type Data = list[tuple[datetime, str]]
LINE = re.compile(
    r"\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2})\] "
    r"(Guard #\d+ begins shift|falls asleep|wakes up)"
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        events = []
        for number, line in enumerate(text.splitlines(), 1):
            match = LINE.fullmatch(line)
            if not match:
                raise ValueError(f"line {number}: invalid guard event")
            try:
                timestamp = datetime.strptime(match[1], "%Y-%m-%d %H:%M")
            except ValueError as error:
                raise ValueError(f"line {number}: invalid timestamp") from error
            events.append((timestamp, match[2]))
        return sorted(events)

    def sleeps(self, data: Data) -> dict[int, Counter[int]]:
        asleep: dict[int, Counter[int]] = defaultdict(Counter)
        guard = None
        start = None
        for timestamp, event in data:
            if event.startswith("Guard"):
                if start is not None:
                    raise ValueError("guard changed while asleep")
                guard = int(event.split()[1][1:])
            elif event == "falls asleep":
                if guard is None or start is not None or timestamp.hour != 0:
                    raise ValueError("invalid sleep event")
                start = timestamp
            else:
                if (
                    guard is None
                    or start is None
                    or timestamp.hour != 0
                    or timestamp.date() != start.date()
                    or timestamp <= start
                ):
                    raise ValueError("invalid wake event")
                asleep[guard].update(range(start.minute, timestamp.minute))
                start = None
        if start is not None or not asleep:
            raise ValueError("incomplete sleep records")
        return dict(asleep)

    def part1(self, data: Data) -> int:
        sleeps = self.sleeps(data)
        guard = max(sleeps, key=lambda ident: sum(sleeps[ident].values()))
        minute = max(sleeps[guard], key=lambda m: sleeps[guard][m])
        return guard * minute

    def part2(self, data: Data) -> int:
        sleeps = self.sleeps(data)
        guard, minute = max(
            (
                (ident, minute)
                for ident, minutes in sleeps.items()
                for minute in minutes
            ),
            key=lambda pair: sleeps[pair[0]][pair[1]],
        )
        return guard * minute


solution = Puzzle(year=2018, day=4, title="Repose Record")
