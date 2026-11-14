"""2017 Day 25: The Halting Problem."""

import re

from src.solution import Solution

type Rule = tuple[int, int, str]
type Data = tuple[str, int, dict[tuple[str, int], Rule]]
HEADER = re.compile(
    r"Begin in state ([A-Z])\.\nPerform a diagnostic checksum after (\d+) steps\."
)
STATE = re.compile(
    r"In state ([A-Z]):\n"
    r"\s+If the current value is ([01]):\n\s+- Write the value ([01])\.\n"
    r"\s+- Move one slot to the (left|right)\.\n"
    r"\s+- Continue with state ([A-Z])\.\n"
    r"\s+If the current value is ([01]):\n\s+- Write the value ([01])\.\n"
    r"\s+- Move one slot to the (left|right)\.\n"
    r"\s+- Continue with state ([A-Z])\."
)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        blocks = text.strip().split("\n\n")
        header = HEADER.fullmatch(blocks[0]) if blocks else None
        if not header:
            raise ValueError("invalid blueprint header")
        initial, raw_steps = header.groups()
        rules = {}
        for block in blocks[1:]:
            match = STATE.fullmatch(block)
            if not match:
                raise ValueError("invalid blueprint state")
            state, v1, w1, d1, n1, v2, w2, d2, n2 = match.groups()
            for value, write, direction, next_state in (
                (v1, w1, d1, n1),
                (v2, w2, d2, n2),
            ):
                key = (state, int(value))
                if key in rules:
                    raise ValueError("duplicate state rule")
                rules[key] = (int(write), 1 if direction == "right" else -1, next_state)
        states = {state for state, _ in rules}
        if (
            initial not in states
            or any((state, value) not in rules for state in states for value in (0, 1))
            or any(next_state not in states for _, _, next_state in rules.values())
        ):
            raise ValueError("incomplete blueprint")
        return initial, int(raw_steps), rules

    def part1(self, data: Data) -> int:
        state, steps, rules = data
        tape: set[int] = set()
        position = 0
        for _ in range(steps):
            write, move, state = rules[state, int(position in tape)]
            if write:
                tape.add(position)
            else:
                tape.discard(position)
            position += move
        return len(tape)

    def part2(self, data: Data) -> None:
        return None


solution = Puzzle(year=2017, day=25, title="The Halting Problem")
