"""2020 Day 13: Shuttle Search."""

from math import gcd, lcm

from src.solution import Solution

type Data = tuple[int, list[tuple[int, int]]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if len(lines) != 2:
            raise ValueError("expected timestamp and bus schedule")
        try:
            timestamp = int(lines[0])
            buses = [
                (offset, int(bus))
                for offset, bus in enumerate(lines[1].split(","))
                if bus != "x"
            ]
            if timestamp < 0 or not buses or any(bus < 1 for _, bus in buses):
                raise ValueError
        except ValueError as error:
            raise ValueError("invalid bus schedule") from error
        return timestamp, buses

    def part1(self, data: Data) -> int:
        timestamp, buses = data
        wait, bus = min(((-timestamp) % bus, bus) for _, bus in buses)
        return wait * bus

    def part2(self, data: Data) -> int:
        time, step = 0, 1
        for offset, bus in data[1]:
            # The gcd test handles non-coprime IDs. Once this bus matches,
            # the LCM preserves every congruence already incorporated.
            if (time + offset) % gcd(step, bus):
                raise ValueError("inconsistent bus schedule")
            while (time + offset) % bus:
                time += step
            step = lcm(step, bus)
        return time


solution = Puzzle(year=2020, day=13, title="Shuttle Search")
