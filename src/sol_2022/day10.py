"""Cathode-Ray Tube -- Advent of Code 2022 Day 10."""

from __future__ import annotations

from src.solution import Solution

Instruction = tuple[str, int]


def run_program(program: list[Instruction]) -> tuple[int, list[str]]:
    """Execute program, returning signal strength sum and CRT output pixels."""
    cycle = 0
    x = 1
    strength_sum = 0
    crt: list[str] = []
    checkpoints = {20, 60, 100, 140, 180, 220}

    def tick() -> None:
        nonlocal cycle, strength_sum
        pos = cycle % 40
        crt.append("#" if abs(pos - x) <= 1 else ".")
        cycle += 1
        if cycle in checkpoints:
            strength_sum += cycle * x

    for op, arg in program:
        if op == "noop":
            tick()
        else:
            tick()
            tick()
            x += arg
    return strength_sum, crt


def render_crt(crt: list[str]) -> list[str]:
    """Convert CRT pixels into 6 rows of 40 characters."""
    return ["".join(crt[i : i + 40]) for i in range(0, len(crt), 40)]


def pattern_key(block: list[str]) -> str:
    """Flatten a 6x4 block for dictionary lookup."""
    return "".join(block)


CHAR_MAP: dict[str, str] = {
    pattern_key(
        [
            ".##.",
            "#..#",
            "#..#",
            "####",
            "#..#",
            "#..#",
        ]
    ): "A",
    pattern_key(
        [
            "###.",
            "#..#",
            "###.",
            "#..#",
            "#..#",
            "###.",
        ]
    ): "B",
    pattern_key(
        [
            ".##.",
            "#..#",
            "#...",
            "#...",
            "#..#",
            ".##.",
        ]
    ): "C",
    pattern_key(
        [
            "###.",
            "#..#",
            "#..#",
            "#..#",
            "#..#",
            "###.",
        ]
    ): "D",
    pattern_key(
        [
            "####",
            "#...",
            "###.",
            "#...",
            "#...",
            "####",
        ]
    ): "E",
    pattern_key(
        [
            "####",
            "#...",
            "###.",
            "#...",
            "#...",
            "#...",
        ]
    ): "F",
    pattern_key(
        [
            ".##.",
            "#..#",
            "#...",
            "#.##",
            "#..#",
            ".###",
        ]
    ): "G",
    pattern_key(
        [
            "#..#",
            "#..#",
            "####",
            "#..#",
            "#..#",
            "#..#",
        ]
    ): "H",
    pattern_key(
        [
            ".##.",
            "..#.",
            "..#.",
            "..#.",
            "..#.",
            ".##.",
        ]
    ): "I",
    pattern_key(
        [
            "..##",
            "...#",
            "...#",
            "...#",
            "#..#",
            ".##.",
        ]
    ): "J",
    pattern_key(
        [
            "#..#",
            "#.#.",
            "##..",
            "#.#.",
            "#.#.",
            "#..#",
        ]
    ): "K",
    pattern_key(
        [
            "#...",
            "#...",
            "#...",
            "#...",
            "#...",
            "####",
        ]
    ): "L",
    pattern_key(
        [
            "#..#",
            "####",
            "####",
            "#..#",
            "#..#",
            "#..#",
        ]
    ): "M",
    pattern_key(
        [
            "#..#",
            "##.#",
            "##.#",
            "#.##",
            "#.##",
            "#..#",
        ]
    ): "N",
    pattern_key(
        [
            ".##.",
            "#..#",
            "#..#",
            "#..#",
            "#..#",
            ".##.",
        ]
    ): "O",
    pattern_key(
        [
            "###.",
            "#..#",
            "#..#",
            "###.",
            "#...",
            "#...",
        ]
    ): "P",
    pattern_key(
        [
            ".##.",
            "#..#",
            "#..#",
            "#.##",
            ".###",
            "...#",
        ]
    ): "Q",
    pattern_key(
        [
            "###.",
            "#..#",
            "#..#",
            "###.",
            "#.#.",
            "#..#",
        ]
    ): "R",
    pattern_key(
        [
            ".###",
            "#...",
            "#...",
            ".##.",
            "...#",
            "###.",
        ]
    ): "S",
    pattern_key(
        [
            "####",
            "..#.",
            "..#.",
            "..#.",
            "..#.",
            "..#.",
        ]
    ): "T",
    pattern_key(
        [
            "#..#",
            "#..#",
            "#..#",
            "#..#",
            "#..#",
            ".##.",
        ]
    ): "U",
    pattern_key(
        [
            "#..#",
            "#..#",
            "#..#",
            "#..#",
            ".##.",
            ".##.",
        ]
    ): "V",
    pattern_key(
        [
            "#..#",
            "#..#",
            "#..#",
            "#..#",
            "####",
            "####",
        ]
    ): "W",
    pattern_key(
        [
            "#..#",
            "#..#",
            ".##.",
            ".##.",
            "#..#",
            "#..#",
        ]
    ): "X",
    pattern_key(
        [
            "#..#",
            "#..#",
            ".##.",
            "..#.",
            "..#.",
            "..#.",
        ]
    ): "Y",
    pattern_key(
        [
            "####",
            "...#",
            "..#.",
            ".#..",
            "#...",
            "####",
        ]
    ): "Z",
}


def decode_crt(lines: list[str]) -> str:
    """Decode block letters from the CRT image."""
    message = []
    for i in range(0, len(lines[0]), 5):
        block = [line[i : i + 4] for line in lines]
        key = pattern_key(block)
        message.append(CHAR_MAP.get(key, "?"))
    return "".join(message)


type Data = list[Instruction]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[Instruction]:
        """Return instruction list."""
        program: list[Instruction] = []
        for line in text.strip().splitlines():
            if not line:
                continue
            parts = line.split()
            if parts[0] == "noop":
                program.append(("noop", 0))
            else:
                program.append(("addx", int(parts[1])))
        return program

    def part1(self, program: list[Instruction]) -> int:
        """Sum of signal strengths at specific cycles."""
        strength, _ = run_program(program)
        return strength

    def part2(self, program: list[Instruction]) -> str:
        """Decode the CRT image into letters."""
        _, crt = run_program(program)
        lines = render_crt(crt)
        return decode_crt(lines)


solution = Puzzle(year=2022, day=10, title="Cathode-Ray Tube")
