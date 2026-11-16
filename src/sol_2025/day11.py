"""2025 Day 11: Reactor."""

from functools import cache

from src.solution import Solution

type Data = dict[str, tuple[str, ...]]


class Puzzle(Solution[Data]):
    """Count routes through the directed reactor device network."""

    def parse(self, text: str) -> Data:
        """Read devices and verify that each destination exists or is out."""
        devices = {}
        for number, line in enumerate(text.splitlines(), 1):
            try:
                name, outputs = line.split(": ")
                targets = tuple(outputs.split())
                if (
                    not name.isascii()
                    or not name.isalpha()
                    or not name.islower()
                    or name in devices
                    or not targets
                    or any(
                        not target.isascii()
                        or not target.isalpha()
                        or not target.islower()
                        for target in targets
                    )
                ):
                    raise ValueError
                devices[name] = targets
            except ValueError as error:
                raise ValueError(f"line {number}: invalid device") from error
        if any(
            target != "out" and target not in devices
            for targets in devices.values()
            for target in targets
        ):
            raise ValueError("unknown output device")
        return devices

    def paths(
        self, data: Data, start: str, required: frozenset[str] = frozenset()
    ) -> int:
        """Count paths from start to out that visit every required device.

        Memoize by node and remaining devices; the active set detects cycles
        without mistaking a previously completed shared subpath for a cycle.

        Raises:
            ValueError: If a reachable device is unknown or a state cycles.
        """
        active: set[tuple[str, frozenset[str]]] = set()

        @cache
        def visit(node: str, remaining: frozenset[str]) -> int:
            remaining = remaining - {node}
            if node == "out":
                return int(not remaining)
            state = (node, remaining)
            if state in active:
                raise ValueError("device graph contains a cycle")
            if node not in data:
                raise ValueError(f"unknown device {node!r}")
            active.add(state)
            total = sum(visit(child, remaining) for child in data[node])
            active.remove(state)
            return total

        return visit(start, required)

    def part1(self, data: Data) -> int:
        """Count routes from you to out."""
        return self.paths(data, "you")

    def part2(self, data: Data) -> int:
        """Count routes from svr to out that visit both dac and fft."""
        return self.paths(data, "svr", frozenset({"dac", "fft"}))


solution = Puzzle(year=2025, day=11, title="Reactor")
