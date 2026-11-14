"""2019 Day 25: Cryostasis."""

import re
from collections import deque
from itertools import combinations

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution

# These known puzzle items halt, trap, or otherwise prevent exploration;
# the blacklist assumes the adventure uses this set of hazardous objects.
DANGEROUS = frozenset(
    {"escape pod", "giant electromagnet", "infinite loop", "molten lava", "photons"}
)
REVERSE = {"north": "south", "south": "north", "east": "west", "west": "east"}


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def read(self, computer: Computer) -> str:
        output = []
        while True:
            value = computer.run()
            if value is None:
                break
            if not 0 <= value <= 127:
                raise ValueError("invalid adventure output")
            output.append(chr(value))
        return "".join(output)

    def command(self, computer: Computer, text: str) -> str:
        computer.inputs.extend(map(ord, text + "\n"))
        return self.read(computer)

    def room(self, text: str) -> tuple[str, list[str], list[str]]:
        titles = list(re.finditer(r"^== (.+) ==$", text, re.MULTILINE))
        if not titles:
            raise ValueError("adventure output does not describe a room")
        title = titles[-1]
        content = text[title.end() :]

        def section(name: str) -> list[str]:
            match = re.search(rf"{re.escape(name)}:\n((?:- .+\n)+)", content)
            return [line[2:] for line in match[1].splitlines()] if match else []

        return title[1], section("Doors here lead"), section("Items here")

    def password(self, text: str) -> int | None:
        match = re.search(r"typing (\d+) on the keypad", text)
        return int(match[1]) if match else None

    def part1(self, data: list[int]) -> int:
        computer = Computer(data)
        initial = self.read(computer)
        if (answer := self.password(initial)) is not None:
            return answer
        start, _, _ = self.room(initial)
        graph: dict[str, dict[str, str]] = {}
        visited = set()
        inventory: set[str] = set()
        checkpoint = None
        exit_direction = None

        def explore(text: str) -> int | None:
            nonlocal checkpoint, exit_direction
            name, doors, items = self.room(text)
            visited.add(name)
            graph.setdefault(name, {})
            if name == "Security Checkpoint":
                checkpoint = name
            for item in items:
                if item not in DANGEROUS:
                    response = self.command(computer, "take " + item)
                    if "You take the" not in response:
                        raise ValueError("could not collect an item")
                    inventory.add(item)
            for direction in doors:
                if direction in graph[name]:
                    continue
                response = self.command(computer, direction)
                if (answer := self.password(response)) is not None:
                    return answer
                if "Alert!" in response:
                    if name != "Security Checkpoint":
                        raise ValueError("unexpected security alert")
                    exit_direction = direction
                    continue
                destination, _, _ = self.room(response)
                graph.setdefault(destination, {})
                graph[name][direction] = destination
                graph[destination][REVERSE[direction]] = name
                if destination not in visited:
                    if (answer := explore(response)) is not None:
                        return answer
                back = self.command(computer, REVERSE[direction])
                if self.room(back)[0] != name:
                    raise ValueError("could not backtrack in adventure")
            return None

        if (answer := explore(initial)) is not None:
            return answer
        if checkpoint is None or exit_direction is None:
            raise ValueError("security checkpoint was not found")
        queue: deque[tuple[str, tuple[str, ...]]] = deque([(start, ())])
        seen = {start}
        route = None
        while queue:
            room, path = queue.popleft()
            if room == checkpoint:
                route = path
                break
            for direction, destination in graph[room].items():
                if destination not in seen:
                    seen.add(destination)
                    queue.append((destination, (*path, direction)))
        if route is None:
            raise ValueError("security checkpoint is unreachable")
        for direction in route:
            self.command(computer, direction)
        carried = set(inventory)
        items = sorted(inventory)
        # The checkpoint accepts an unknown inventory weight. Try each subset,
        # changing only the items that differ from the previous attempt.
        for size in range(len(items) + 1):
            for combination in combinations(items, size):
                desired = set(combination)
                for item in sorted(carried - desired):
                    self.command(computer, "drop " + item)
                for item in sorted(desired - carried):
                    self.command(computer, "take " + item)
                carried = desired
                response = self.command(computer, exit_direction)
                if (answer := self.password(response)) is not None:
                    return answer
                if "Alert!" not in response:
                    raise ValueError("unexpected pressure-floor response")
        raise ValueError("no inventory combination passed the checkpoint")

    def part2(self, data: list[int]) -> None:
        return None


solution = Puzzle(year=2019, day=25, title="Cryostasis")
