"""Supply Stacks -- Advent of Code 2022 Day 5."""

from __future__ import annotations

from dataclasses import dataclass

from src.solution import Solution


@dataclass
class Move:
    """Represent a single crate move command.

    Attributes:
        count: Number of crates to move.
        source: Index of the source stack.
        target: Index of the destination stack.
    """

    count: int
    source: int
    target: int


type Data = tuple[list[list[str]], list[Move]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> tuple[list[list[str]], list[Move]]:
        """Parse crate stacks and moves."""
        drawing, moves_raw = text.split("\n\n")
        rows = drawing.splitlines()
        stack_count = int(rows[-1].split()[-1])
        stacks: list[list[str]] = [[] for _ in range(stack_count)]

        for line in reversed(rows[:-1]):
            for idx in range(stack_count):
                pos = 1 + idx * 4
                if pos < len(line) and line[pos].strip():
                    stacks[idx].append(line[pos])

        moves: list[Move] = []
        for line in moves_raw.strip().splitlines():
            parts = line.split()
            moves.append(Move(int(parts[1]), int(parts[3]) - 1, int(parts[5]) - 1))
        return stacks, moves

    def part1(self, parsed: tuple[list[list[str]], list[Move]]) -> str:
        """Move crates individually."""
        stacks, moves = parsed
        stacks = [stack.copy() for stack in stacks]
        for move in moves:
            for _ in range(move.count):
                crate = stacks[move.source].pop()
                stacks[move.target].append(crate)
        return "".join(stack[-1] for stack in stacks)

    def part2(self, parsed: tuple[list[list[str]], list[Move]]) -> str:
        """Move crates in batches preserving order."""
        stacks, moves = parsed
        stacks = [stack.copy() for stack in stacks]
        for move in moves:
            batch = stacks[move.source][-move.count :]
            stacks[move.source] = stacks[move.source][: -move.count]
            stacks[move.target].extend(batch)
        return "".join(stack[-1] for stack in stacks)


solution = Puzzle(year=2022, day=5, title="Supply Stacks")
