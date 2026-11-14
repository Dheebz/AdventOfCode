"""Dive! -- Advent of Code 2021 Day 2."""

from __future__ import annotations

from src.solution import Solution

Command = tuple[str, int]


def parse_input(raw: str) -> list[Command]:
    """Return navigation commands."""
    commands: list[Command] = []
    for line in raw.strip().splitlines():
        if not line.strip():
            continue
        direction, value = line.split()
        commands.append((direction, int(value)))
    return commands


def solve_part_one(commands: list[Command]) -> int:
    """Horizontal position times depth."""
    horizontal = 0
    depth = 0
    for direction, value in commands:
        if direction == "forward":
            horizontal += value
        elif direction == "down":
            depth += value
        elif direction == "up":
            depth -= value
    return horizontal * depth


def solve_part_two(commands: list[Command]) -> int:
    """Product using aim-based movement."""
    horizontal = 0
    depth = 0
    aim = 0
    for direction, value in commands:
        if direction == "forward":
            horizontal += value
            depth += aim * value
        elif direction == "down":
            aim += value
        elif direction == "up":
            aim -= value
    return horizontal * depth


class Puzzle(Solution[list[Command]]):
    def parse(self, text: str) -> list[Command]:
        """Return navigation commands."""
        return parse_input(text)

    def part1(self, data: list[Command]) -> int:
        """Horizontal position times depth."""
        return solve_part_one(data)

    def part2(self, data: list[Command]) -> int:
        """Product using aim-based movement."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=2, title="Dive!")
