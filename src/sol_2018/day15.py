"""2018 Day 15: Beverage Bandits."""

from collections import deque
from dataclasses import dataclass
from itertools import count

from src.solution import Solution

type Coordinate = tuple[int, int]


@dataclass
class Unit:
    """A combatant's faction, current position, hit points, and attack power."""

    kind: str
    position: Coordinate
    hp: int = 200
    attack: int = 3


type Data = tuple[set[Coordinate], list[tuple[str, Coordinate]]]


def neighbors(position: Coordinate) -> tuple[Coordinate, ...]:
    """Return adjacent squares in reading order: up, left, right, then down."""
    x, y = position
    return ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1))


def reading(position: Coordinate) -> tuple[int, int]:
    """Return a row-first sort key for an `(x, y)` coordinate."""
    return position[1], position[0]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        lines = text.splitlines()
        if (
            not lines
            or not lines[0]
            or any(
                len(line) != len(lines[0]) or set(line) - {"#", ".", "E", "G"}
                for line in lines
            )
        ):
            raise ValueError("expected a rectangular battle map")
        floor = {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char != "#"
        }
        units = [
            (char, (x, y))
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char in "EG"
        ]
        if not units:
            raise ValueError("no units")
        return floor, units

    def combat(
        self, data: Data, elf_attack: int = 3, *, stop_on_elf_death: bool = False
    ) -> tuple[int, bool]:
        """Simulate combat with the puzzle's movement and reading-order tie breaks.

        Args:
            data: Traversable floor and initial unit positions.
            elf_attack: Attack power assigned to each elf.
            stop_on_elf_death: Stop early when a casualty rules out this attack power.

        Returns:
            Combat outcome and whether an elf died; an early-stop outcome is not
            a completed combat score.
        """
        floor, initial = data
        units = [
            Unit(kind, position, attack=elf_attack if kind == "E" else 3)
            for kind, position in initial
        ]
        occupied = {unit.position: unit for unit in units}
        rounds = 0
        elf_died = False
        while True:
            changed = False
            for unit in sorted(
                (unit for unit in units if unit.hp > 0),
                key=lambda unit: reading(unit.position),
            ):
                if unit.hp <= 0:
                    continue
                enemies = [
                    other for other in units if other.hp > 0 and other.kind != unit.kind
                ]
                if not enemies:
                    return rounds * sum(
                        other.hp for other in units if other.hp > 0
                    ), elf_died
                adjacent = [
                    occupied[p]
                    for p in neighbors(unit.position)
                    if p in occupied and occupied[p].kind != unit.kind
                ]
                if not adjacent:
                    targets = {
                        p
                        for enemy in enemies
                        for p in neighbors(enemy.position)
                        if p in floor and p not in occupied
                    }
                    distances = {unit.position: 0}
                    queue = deque([unit.position])
                    while queue:
                        current = queue.popleft()
                        for position in neighbors(current):
                            if (
                                position in floor
                                and position not in occupied
                                and position not in distances
                            ):
                                distances[position] = distances[current] + 1
                                queue.append(position)
                    reachable = targets & distances.keys()
                    if reachable:
                        # Resolve destination first, then search backward to
                        # choose the first step in reading order on a shortest path.
                        destination = min(
                            reachable, key=lambda p: (distances[p], *reading(p))
                        )
                        backwards = {destination: 0}
                        queue = deque([destination])
                        while queue:
                            current = queue.popleft()
                            for position in neighbors(current):
                                if (
                                    position in floor
                                    and (
                                        position not in occupied
                                        or position == unit.position
                                    )
                                    and position not in backwards
                                ):
                                    backwards[position] = backwards[current] + 1
                                    queue.append(position)
                        choices = [
                            position
                            for position in neighbors(unit.position)
                            if position in backwards
                            and backwards[position] == distances[destination] - 1
                        ]
                        del occupied[unit.position]
                        unit.position = min(choices, key=reading)
                        occupied[unit.position] = unit
                        changed = True
                    adjacent = [
                        occupied[p]
                        for p in neighbors(unit.position)
                        if p in occupied and occupied[p].kind != unit.kind
                    ]
                if adjacent:
                    target = min(
                        adjacent, key=lambda enemy: (enemy.hp, *reading(enemy.position))
                    )
                    target.hp -= unit.attack
                    changed = True
                    if target.hp <= 0:
                        del occupied[target.position]
                        if target.kind == "E":
                            elf_died = True
                            if stop_on_elf_death:
                                return 0, True
            if not changed:
                raise ValueError("battle is a stalemate")
            rounds += 1

    def part1(self, data: Data) -> int:
        return self.combat(data)[0]

    def part2(self, data: Data) -> int:
        if not any(kind == "E" for kind, _ in data[1]):
            raise ValueError("no elves")
        for attack in count(3):
            outcome, died = self.combat(data, attack, stop_on_elf_death=True)
            if not died:
                return outcome
        raise AssertionError("unreachable")


solution = Puzzle(year=2018, day=15, title="Beverage Bandits")
