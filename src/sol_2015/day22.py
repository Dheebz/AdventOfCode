"""2015 Day 22: Wizard Simulator 20XX."""

import heapq

from src.solution import Solution


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        try:
            fields = dict(line.split(": ") for line in text.splitlines())
            hp, damage = int(fields["Hit Points"]), int(fields["Damage"])
            if len(fields) != 2 or hp <= 0 or damage <= 0:
                raise ValueError
            return hp, damage
        except (KeyError, ValueError) as error:
            raise ValueError("expected boss hit points and damage") from error

    def least_mana(
        self,
        boss: tuple[int, int],
        *,
        hard: bool = False,
        hp: int = 50,
        mana: int = 500,
    ) -> int:
        """Find the minimum mana needed to win by uniform-cost state search.

        Args:
            boss: Boss hit points and attack damage.
            hard: Deduct one player hit point at the start of each player turn.
            hp: Starting player hit points.
            mana: Starting player mana.

        Returns:
            The smallest mana cost of a winning spell sequence.

        Raises:
            ValueError: If no winning sequence is reachable.
        """
        # A state is at the start of the player's turn, before hard-mode damage
        # or effects. For equal states a more expensive route cannot improve it.
        queue = [(0, hp, mana, boss[0], 0, 0, 0)]
        seen = {}
        best = float("inf")
        while queue:
            spent, hp, mana, enemy, shield, poison, recharge = heapq.heappop(queue)
            state = (hp, mana, enemy, shield, poison, recharge)
            if spent >= best or spent >= seen.get(state, float("inf")):
                continue
            seen[state] = spent
            hp -= hard
            if hp <= 0:
                continue
            enemy -= 3 if poison else 0
            mana += 101 if recharge else 0
            shield, poison, recharge = (
                max(0, shield - 1),
                max(0, poison - 1),
                max(0, recharge - 1),
            )
            if enemy <= 0:
                best = min(best, spent)
                continue
            for cost, spell in [
                (53, "missile"),
                (73, "drain"),
                (113, "shield"),
                (173, "poison"),
                (229, "recharge"),
            ]:
                if (
                    mana < cost
                    or (spell == "shield" and shield)
                    or (spell == "poison" and poison)
                    or (spell == "recharge" and recharge)
                ):
                    continue
                h, m, e, s, p, r = hp, mana - cost, enemy, shield, poison, recharge
                if spell == "missile":
                    e -= 4
                elif spell == "drain":
                    e -= 2
                    h += 2
                elif spell == "shield":
                    s = 6
                elif spell == "poison":
                    p = 6
                else:
                    r = 5
                total = spent + cost
                if e <= 0:
                    best = min(best, total)
                    continue
                e -= 3 if p else 0
                m += 101 if r else 0
                s, p, r = max(0, s - 1), max(0, p - 1), max(0, r - 1)
                if e <= 0:
                    best = min(best, total)
                    continue
                armor = 7 if s else 0
                h -= max(1, boss[1] - armor)
                if h > 0 and total < best:
                    heapq.heappush(queue, (total, h, m, e, s, p, r))
        if best == float("inf"):
            raise ValueError("boss cannot be defeated")
        return int(best)

    def part1(self, data: tuple[int, int]) -> int:
        return self.least_mana(data)

    def part2(self, data: tuple[int, int]) -> int:
        return self.least_mana(data, hard=True)


solution = Puzzle(year=2015, day=22, title="Wizard Simulator 20XX")
