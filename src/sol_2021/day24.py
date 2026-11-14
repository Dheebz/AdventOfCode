"""Arithmetic Logic Unit -- Advent of Code 2021 Day 24."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[list[str]]:
    """Return the program split into blocks per input digit."""
    lines = [line.strip() for line in raw.strip().splitlines() if line.strip()]
    block_size = 18
    return [lines[i : i + block_size] for i in range(0, len(lines), block_size)]


def extract_parameters(blocks: list[list[str]]) -> list[tuple[int, int, int]]:
    """Return (div_z, add_x, add_y) from the puzzle's fixed 18-line blocks.

    The instruction layout is assumed, not validated as a general ALU program.
    """
    params = []
    for block in blocks:
        div_z = int(block[4].split()[-1])
        add_x = int(block[5].split()[-1])
        add_y = int(block[15].split()[-1])
        params.append((div_z, add_x, add_y))
    return params


def find_model_number(params: list[tuple[int, int, int]], maximize: bool) -> int:
    """Construct the largest or smallest valid model number."""
    digits = [0] * 14
    stack: list[tuple[int, int]] = []  # index, add_y
    constraints: list[tuple[int, int, int]] = []  # current_idx, prev_idx, offset

    for idx, (div_z, add_x, add_y) in enumerate(params):
        # In this MONAD program, div_z=1 pushes a digit-derived value and each
        # other block pops one, yielding a constraint between the two digits.
        if div_z == 1:
            stack.append((idx, add_y))
        else:
            prev_idx, prev_add_y = stack.pop()
            offset = prev_add_y + add_x
            constraints.append((idx, prev_idx, offset))

    for idx, prev_idx, offset in constraints:
        if maximize:
            candidates = range(9, 0, -1)
        else:
            candidates = range(1, 10)
        chosen_prev = chosen_current = None
        for d_prev in candidates:
            d_curr = d_prev + offset
            if 1 <= d_curr <= 9:
                chosen_prev = d_prev
                chosen_current = d_curr
                break
        if chosen_prev is None or chosen_current is None:
            raise ValueError("no valid digit assignment")
        digits[prev_idx] = chosen_prev
        digits[idx] = chosen_current

    number = int("".join(str(d) for d in digits))
    return number


def solve_part_one(blocks: list[list[str]]) -> int:
    """Largest valid model number."""
    params = extract_parameters(blocks)
    return find_model_number(params, maximize=True)


def solve_part_two(blocks: list[list[str]]) -> int:
    """Smallest valid model number."""
    params = extract_parameters(blocks)
    return find_model_number(params, maximize=False)


class Puzzle(Solution[list[list[str]]]):
    def parse(self, text: str) -> list[list[str]]:
        """Return the program split into blocks per input digit."""
        return parse_input(text)

    def part1(self, data: list[list[str]]) -> int:
        """Largest valid model number."""
        return solve_part_one(data)

    def part2(self, data: list[list[str]]) -> int:
        """Smallest valid model number."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=24, title="Arithmetic Logic Unit")
