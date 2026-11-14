"""Dirac Dice -- Advent of Code 2021 Day 21."""

from __future__ import annotations

from functools import cache

from src.solution import Solution


def parse_input(raw: str) -> tuple[int, int]:
    """Parse the starting positions for both players.

    Args:
        raw: Two-line input specifying each player's starting location.

    Returns:
        Tuple of 1-based starting positions for player 1 and player 2.
    """
    lines = raw.strip().splitlines()
    p1 = int(lines[0].split(":")[1])
    p2 = int(lines[1].split(":")[1])
    return p1, p2


def solve_part_one(data: tuple[int, int]) -> int:
    """Simulate the deterministic dice game.

    Args:
        data: Tuple containing the two players' starting positions.

    Returns:
        Product of the losing player's score and the number of dice rolls.
    """
    p1, p2 = data
    scores = [0, 0]
    positions = [p1 - 1, p2 - 1]  # zero-based
    die = 1
    rolls = 0
    player = 0
    while True:
        move = 0
        for _ in range(3):
            move += die
            die = die % 100 + 1
            rolls += 1
        positions[player] = (positions[player] + move) % 10
        scores[player] += positions[player] + 1
        if scores[player] >= 1000:
            return scores[1 - player] * rolls
        player = 1 - player


@cache
def quantum_round(p1: int, p2: int, s1: int, s2: int, turn: int) -> tuple[int, int]:
    """Compute win counts for each player from the current quantum state.

    Args:
        p1: Position of player 1 (zero-based).
        p2: Position of player 2 (zero-based).
        s1: Score of player 1.
        s2: Score of player 2.
        turn: Player whose turn it is (0 or 1).

    Returns:
        Tuple (wins1, wins2) for all universes from this state.
    """
    if s1 >= 21:
        return (1, 0)
    if s2 >= 21:
        return (0, 1)

    wins1 = wins2 = 0
    for roll_sum, count in ROLL_COUNTS.items():
        if turn == 0:
            new_p1 = (p1 + roll_sum) % 10
            new_s1 = s1 + new_p1 + 1
            w1, w2 = quantum_round(new_p1, p2, new_s1, s2, 1)
        else:
            new_p2 = (p2 + roll_sum) % 10
            new_s2 = s2 + new_p2 + 1
            w1, w2 = quantum_round(p1, new_p2, s1, new_s2, 0)
        wins1 += w1 * count
        wins2 += w2 * count
    return wins1, wins2


ROLL_COUNTS = {
    3: 1,
    4: 3,
    5: 6,
    6: 7,
    7: 6,
    8: 3,
    9: 1,
}


def solve_part_two(data: tuple[int, int]) -> int:
    """Count the winning universes for both players.

    Args:
        data: Tuple containing the two players' starting positions.

    Returns:
        Larger of the two win counts.
    """
    p1, p2 = data
    wins = quantum_round(p1 - 1, p2 - 1, 0, 0, 0)
    return max(wins)


class Puzzle(Solution[tuple[int, int]]):
    def parse(self, text: str) -> tuple[int, int]:
        """Parse the starting positions for both players."""
        return parse_input(text)

    def part1(self, data: tuple[int, int]) -> int:
        """Simulate the deterministic dice game."""
        return solve_part_one(data)

    def part2(self, data: tuple[int, int]) -> int:
        """Count the winning universes for both players."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=21, title="Dirac Dice")
