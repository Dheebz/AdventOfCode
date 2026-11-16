"""2023 Day 8: Haunted Wasteland."""

from __future__ import annotations

from math import lcm

from src.solution import Solution

Network = dict[str, tuple[str, str]]


def parse_input(raw: str) -> tuple[str, Network]:
    """Parse the maze description into instructions and network nodes.

    Args:
        raw: Puzzle text containing an instruction section and node list.

    Returns:
        Tuple containing the instruction string and node mapping.
    """
    blocks = raw.strip().split("\n\n")
    instructions = blocks[0].strip()
    nodes: Network = {}
    for line in blocks[1].splitlines():
        name, rest = line.split(" = ")
        left, right = rest.strip("()").split(", ")
        nodes[name] = (left, right)
    return instructions, nodes


def walk(instructions: str, nodes: Network, start: str, target_suffix: str) -> int:
    """Walk the network until a node with the desired suffix is reached.

    Args:
        instructions: String of ``L``/``R`` turns for navigation.
        nodes: Map of node names to their ``(left, right)`` neighbors.
        start: Starting node name.
        target_suffix: Node name suffix that marks the goal.

    Returns:
        Number of steps taken to reach a goal node.
    """
    steps = 0
    current = start
    idx = 0
    while not current.endswith(target_suffix):
        turn = instructions[idx % len(instructions)]
        current = nodes[current][0] if turn == "L" else nodes[current][1]
        steps += 1
        idx += 1
    return steps


def solve_part_one(parsed: tuple[str, Network]) -> int:
    """Compute how many steps it takes the ghost to travel from AAA to ZZZ.

    Args:
        parsed: Tuple containing the instruction string and node network.

    Returns:
        Steps walked between ``AAA`` and ``ZZZ`` during the first traversal.
    """
    instructions, nodes = parsed
    return walk(instructions, nodes, "AAA", "ZZZ")


def solve_part_two(parsed: tuple[str, Network]) -> int:
    """Compute the least common multiple of all ghost cycles.

    The puzzle input reaches a goal first after one full cycle for each start,
    and the goal phases align at the cycle multiples. First-hit LCM is not a
    general solution for networks with offsets or multiple goals per cycle.

    Args:
        parsed: Tuple containing the instruction string and node network.

    Returns:
        Least common multiple of cycle lengths starting at each ``*A`` node.
    """
    instructions, nodes = parsed
    starts = [name for name in nodes if name.endswith("A")]
    cycles = [walk(instructions, nodes, start, "Z") for start in starts]
    result = 1
    for c in cycles:
        result = lcm(result, c)
    return result


type Data = tuple[str, Network]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=8, title="Haunted Wasteland")
