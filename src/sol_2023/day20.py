"""2023 Day 20: Pulse Propagation."""

from __future__ import annotations

from collections import deque
from copy import deepcopy
from dataclasses import dataclass, field
from math import lcm

from src.solution import Solution


@dataclass
class Module:
    """Represent a logic module in the pulse propagation network.

    Attributes:
        kind: Gate type: broadcaster, flip-flop, or conjunction.
        dests: Names of the modules that receive this module's pulses.
        state: Toggle state for throttling modules (``%``).
        memory: Stored inputs for conjunction modules (``&``).
    """

    kind: str  # "broadcaster", "%", "&"
    dests: list[str]
    state: bool = False  # for flip-flop
    memory: dict[str, bool] = field(default_factory=dict)


Modules = dict[str, Module]


def parse_input(raw: str) -> Modules:
    """Parse the raw module descriptions into a module map.

    Args:
        raw: Input text containing one module per line followed by its destinations.

    Returns:
        Map of module names to initialized ``Module`` instances.
    """
    modules: Modules = {}
    lines = raw.strip().splitlines()
    for line in lines:
        name_part, dest_part = line.split(" -> ")
        dests = dest_part.split(", ")
        if name_part == "broadcaster":
            name = "broadcaster"
            kind = "broadcaster"
        else:
            kind = name_part[0]
            name = name_part[1:]
        modules[name] = Module(kind, dests)

    # Initialize conjunction memories
    for name, module in modules.items():
        for dest in module.dests:
            if dest in modules and modules[dest].kind == "&":
                modules[dest].memory[name] = False
    return modules


def press_button(modules: Modules) -> tuple[int, int]:
    """Simulate a single button press through the network.

    Args:
        modules: Module graph that reacts to pulses.

    Returns:
        Tuple(low, high) counts of pulses emitted during the press.
    """
    low = high = 0
    queue = deque([("button", "broadcaster", False)])
    while queue:
        src, dest, pulse = queue.popleft()
        if pulse:
            high += 1
        else:
            low += 1
        if dest not in modules:
            continue
        module = modules[dest]
        if module.kind == "broadcaster":
            for nxt in module.dests:
                queue.append((dest, nxt, pulse))
        elif module.kind == "%":
            if pulse:
                continue
            module.state = not module.state
            out = module.state
            for nxt in module.dests:
                queue.append((dest, nxt, out))
        else:  # conjunction
            module.memory[src] = pulse
            out = not all(module.memory.values())
            for nxt in module.dests:
                queue.append((dest, nxt, out))
    return low, high


def solve_part_one(modules: Modules) -> int:
    """Multiply the pulse totals after repeating the press 1000 times.

    Args:
        modules: Module graph to simulate.

    Returns:
        Product of the total low and high pulses after 1000 presses.
    """
    mods = deepcopy(modules)
    total_low = total_high = 0
    for _ in range(1000):
        low, high = press_button(mods)
        total_low += low
        total_high += high
    return total_low * total_high


def solve_part_two(modules: Modules) -> int:
    """Find the aligned input cycles of the conjunction feeding rx.

    This shortcut assumes the input's first high pulse from each upstream
    branch is its period and that those cycles align at their least common
    multiple; arbitrary pulse networks do not necessarily have this property.

    Args:
        modules: Module graph to inspect.

    Returns:
        Least common multiple of the first high-pulse press for each input.
    """
    # Identify the conjunction feeding rx
    target = next(name for name, mod in modules.items() if "rx" in mod.dests)
    inputs = list(modules[target].memory.keys())
    cycles: dict[str, int] = {}

    mods = deepcopy(modules)
    presses = 0
    while len(cycles) < len(inputs):
        presses += 1
        queue = deque([("button", "broadcaster", False)])
        while queue:
            src, dest, pulse = queue.popleft()
            if dest == target and pulse and src in inputs and src not in cycles:
                cycles[src] = presses
            if dest not in mods:
                continue
            module = mods[dest]
            if module.kind == "broadcaster":
                for nxt in module.dests:
                    queue.append((dest, nxt, pulse))
            elif module.kind == "%":
                if pulse:
                    continue
                module.state = not module.state
                out = module.state
                for nxt in module.dests:
                    queue.append((dest, nxt, out))
            else:
                module.memory[src] = pulse
                out = not all(module.memory.values())
                for nxt in module.dests:
                    queue.append((dest, nxt, out))
    result = 1
    for val in cycles.values():
        result = lcm(result, val)
    return result


type Data = Modules


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=20, title="Pulse Propagation")
