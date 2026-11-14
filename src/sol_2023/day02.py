"""2023 Day 2: Cube Conundrum."""

from __future__ import annotations

from src.solution import Solution

CubeSet = dict[str, int]

Game = tuple[int, list[CubeSet]]


def parse_input(raw: str) -> list[Game]:
    """Return list of games with draws."""
    games: list[Game] = []
    for line in raw.strip().splitlines():
        left, right = line.split(":")
        game_id = int(left.split()[1])
        draws: list[CubeSet] = []
        for draw in right.split(";"):
            cubes: CubeSet = {"red": 0, "green": 0, "blue": 0}
            for part in draw.strip().split(","):
                if not part.strip():
                    continue
                count_str, color = part.strip().split()
                cubes[color] = int(count_str)
            draws.append(cubes)
        games.append((game_id, draws))
    return games


def solve_part_one(games: list[Game]) -> int:
    """Sum IDs of games possible with given limits."""
    limits = {"red": 12, "green": 13, "blue": 14}
    total = 0
    for game_id, draws in games:
        if all(
            cubes["red"] <= limits["red"]
            and cubes["green"] <= limits["green"]
            and cubes["blue"] <= limits["blue"]
            for cubes in draws
        ):
            total += game_id
    return total


def solve_part_two(games: list[Game]) -> int:
    """Sum of powers of minimum sets per game."""
    power_sum = 0
    for _, draws in games:
        needed = {"red": 0, "green": 0, "blue": 0}
        for cubes in draws:
            for color in needed:
                needed[color] = max(needed[color], cubes[color])
        power_sum += needed["red"] * needed["green"] * needed["blue"]
    return power_sum


type Data = list[Game]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=2, title="Cube Conundrum")
