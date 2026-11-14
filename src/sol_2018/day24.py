"""2018 Day 24: Immune System Simulator 20XX."""

import re
from dataclasses import dataclass, replace
from itertools import count

from src.solution import Solution

LINE = re.compile(
    r"(\d+) units each with (\d+) hit points(?: \(([^)]+)\))? "
    r"with an attack that does (\d+) (\w+) damage at initiative (\d+)"
)


@dataclass
class Group:
    army: int
    units: int
    hp: int
    damage: int
    attack: str
    initiative: int
    weak: frozenset[str]
    immune: frozenset[str]

    @property
    def power(self) -> int:
        return self.units * self.damage

    def damage_to(self, other: Group) -> int:
        if self.attack in other.immune:
            return 0
        return self.power * (2 if self.attack in other.weak else 1)


type Data = list[Group]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        groups = []
        army = -1
        for number, line in enumerate(text.splitlines(), 1):
            if not line:
                continue
            if line == "Immune System:":
                army = 0
                continue
            if line == "Infection:":
                army = 1
                continue
            match = LINE.fullmatch(line)
            if not match or army < 0:
                raise ValueError(f"line {number}: invalid group")
            units, hp, traits, damage, attack, initiative = match.groups()
            weak: set[str] = set()
            immune: set[str] = set()
            if traits:
                for part in traits.split("; "):
                    if part.startswith("weak to "):
                        weak.update(part.removeprefix("weak to ").split(", "))
                    elif part.startswith("immune to "):
                        immune.update(part.removeprefix("immune to ").split(", "))
                    else:
                        raise ValueError(f"line {number}: invalid traits")
            if (
                weak & immune
                or min(int(units), int(hp), int(damage), int(initiative)) < 1
            ):
                raise ValueError(f"line {number}: invalid group values")
            groups.append(
                Group(
                    army,
                    int(units),
                    int(hp),
                    int(damage),
                    attack,
                    int(initiative),
                    frozenset(weak),
                    frozenset(immune),
                )
            )
        if {group.army for group in groups} != {0, 1} or len(
            {group.initiative for group in groups}
        ) != len(groups):
            raise ValueError("expected both armies with distinct initiatives")
        return groups

    def battle(self, data: Data, boost: int = 0) -> tuple[int | None, int]:
        groups = [
            replace(group, damage=group.damage + (boost if group.army == 0 else 0))
            for group in data
        ]
        while {group.army for group in groups if group.units > 0} == {0, 1}:
            choices: dict[int, int] = {}
            targeted: set[int] = set()
            for i in sorted(
                range(len(groups)),
                key=lambda i: (groups[i].power, groups[i].initiative),
                reverse=True,
            ):
                attacker = groups[i]
                if attacker.units <= 0:
                    continue
                targets = [
                    j
                    for j, target in enumerate(groups)
                    if target.units > 0
                    and target.army != attacker.army
                    and j not in targeted
                    and attacker.damage_to(target) > 0
                ]
                if targets:
                    selected = max(
                        targets,
                        key=lambda j: (
                            attacker.damage_to(groups[j]),
                            groups[j].power,
                            groups[j].initiative,
                        ),
                    )
                    choices[i] = selected
                    targeted.add(selected)
            killed = 0
            for i in sorted(choices, key=lambda i: groups[i].initiative, reverse=True):
                attacker, target = groups[i], groups[choices[i]]
                if attacker.units <= 0:
                    continue
                losses = min(target.units, attacker.damage_to(target) // target.hp)
                target.units -= losses
                killed += losses
            if killed == 0:
                return None, sum(group.units for group in groups)
        survivors = [group for group in groups if group.units > 0]
        return (survivors[0].army if survivors else None), sum(
            group.units for group in survivors
        )

    def part1(self, data: Data) -> int:
        winner, units = self.battle(data)
        if winner is None:
            raise ValueError("battle is a stalemate")
        return units

    def part2(self, data: Data) -> int:
        for boost in count():
            winner, units = self.battle(data, boost)
            if winner == 0:
                return units
        raise AssertionError("unreachable")


solution = Puzzle(year=2018, day=24, title="Immune System Simulator 20XX")
