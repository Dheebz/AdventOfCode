"""2023 Day 15: Lens Library."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> list[str]:
    """Parse the raw instruction list into strings.

    Args:
        raw: Comma-separated instructions.

    Returns:
        List of instruction tokens.
    """
    return raw.strip().split(",")


def hash_step(text: str) -> int:
    """Compute the HASH value for the given step label.

    Args:
        text: Label text whose hash is being computed.

    Returns:
        Computed hash value modulo 256.
    """
    value = 0
    for ch in text:
        value = ((value + ord(ch)) * 17) % 256
    return value


def solve_part_one(steps: list[str]) -> int:
    """Sum the hashes for each instruction in the list.

    Args:
        steps: Parsed instruction labels.

    Returns:
        Sum of each `hash_step` result after parsing all steps.
    """
    return sum(hash_step(step) for step in steps)


def solve_part_two(steps: list[str]) -> int:
    """Compute the focusing power metric after applying every step.

    Args:
        steps: Parsed instruction labels.

    Returns:
        Calculated focusing power value derived from lens boxes.
    """
    boxes: list[list[tuple[str, int]]] = [[] for _ in range(256)]
    for step in steps:
        if step.endswith("-"):
            label = step[:-1]
            box = boxes[hash_step(label)]
            boxes[hash_step(label)] = [item for item in box if item[0] != label]
        else:
            label, focal_str = step.split("=")
            focal = int(focal_str)
            idx = hash_step(label)
            box = boxes[idx]
            for i, (lab, _) in enumerate(box):
                if lab == label:
                    box[i] = (label, focal)
                    break
            else:
                box.append((label, focal))
    power = 0
    for box_idx, box in enumerate(boxes):
        for slot, (_, focal) in enumerate(box, start=1):
            power += (box_idx + 1) * slot * focal
    return power


type Data = list[str]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=15, title="Lens Library")
