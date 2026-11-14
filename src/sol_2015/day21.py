"""2015 Day 21: RPG Simulator 20XX."""

from itertools import combinations

from src.solution import Solution

type Item = tuple[int, int, int]
WEAPONS: list[Item] = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
ARMOR: list[Item] = [
    (0, 0, 0),
    (13, 0, 1),
    (31, 0, 2),
    (53, 0, 3),
    (75, 0, 4),
    (102, 0, 5),
]
RINGS: list[Item] = [
    (25, 1, 0),
    (50, 2, 0),
    (100, 3, 0),
    (20, 0, 1),
    (40, 0, 2),
    (80, 0, 3),
]


class Puzzle(Solution[tuple[int, int, int]]):
    def parse(self, text: str) -> tuple[int, int, int]:
        try:
            fields = dict(line.split(": ") for line in text.splitlines())
            values = tuple(
                int(fields[name]) for name in ("Hit Points", "Damage", "Armor")
            )
            if len(fields) != 3 or values[0] <= 0 or min(values[1:]) < 0:
                raise ValueError
            return values[0], values[1], values[2]
        except (KeyError, ValueError) as error:
            raise ValueError("expected boss hit points, damage and armor") from error

    def costs(self, boss: tuple[int, int, int], *, win: bool) -> list[int]:
        hp, damage, armor = boss
        costs = []
        for weapon in WEAPONS:
            for protection in ARMOR:
                for count in range(3):
                    for rings in combinations(RINGS, count):
                        items = (weapon, protection, *rings)
                        cost, attack, defense = (
                            sum(item[i] for item in items) for i in range(3)
                        )
                        player_hit = max(1, attack - armor)
                        boss_hit = max(1, damage - defense)
                        player_turns = (hp + player_hit - 1) // player_hit
                        boss_turns = (100 + boss_hit - 1) // boss_hit
                        if (player_turns <= boss_turns) == win:
                            costs.append(cost)
        return costs

    def part1(self, data: tuple[int, int, int]) -> int:
        return min(self.costs(data, win=True))

    def part2(self, data: tuple[int, int, int]) -> int:
        return max(self.costs(data, win=False))


solution = Puzzle(year=2015, day=21, title="RPG Simulator 20XX")
