"""Advent of Code 2024 Day 24: Crossed Wires."""

from __future__ import annotations

from src.solution import Solution

Gate = tuple[str, str, str]


def collect_z_wires(gates: dict[str, Gate]) -> list[str]:
    """Return sorted ``z`` wire names present in the gate map.

    Args:
        gates: Map of gate outputs to their (operator, input_a, input_b) tuples.

    Returns:
        Sorted list of wire names that begin with ``z``.
    """
    return sorted(
        (name for name in gates if name.startswith("z")), key=lambda s: int(s[1:])
    )


def parse_input(raw: str) -> tuple[dict[str, int], dict[str, Gate]]:
    """Parse the gate definitions and initial wire values.

    Args:
        raw: Puzzle input with two sections separated by a blank line.

    Returns:
        Tuple containing the initial wire values and gate map.
    """
    first, second = raw.strip().split("\n\n")
    values: dict[str, int] = {}
    for line in first.splitlines():
        name, val = line.split(": ")
        values[name] = int(val)

    gates: dict[str, Gate] = {}
    for line in second.splitlines():
        a, op, b, _, out = line.split()
        gates[out] = (op, a, b)
    return values, gates


def simulate(values: dict[str, int], gates: dict[str, Gate]) -> dict[str, int]:
    """Run the gate simulation until all wires resolve.

    Args:
        values: Map of wire names to initial bits.
        gates: Gate definitions keyed by output wire.

    Returns:
        All resolved wire values after the simulation.
    """
    resolved = dict(values)
    pending = dict(gates)
    while pending:
        progressed = False
        for out, (op, a, b) in list(pending.items()):
            if a in resolved and b in resolved:
                av, bv = resolved[a], resolved[b]
                if op == "AND":
                    resolved[out] = av & bv
                elif op == "OR":
                    resolved[out] = av | bv
                elif op == "XOR":
                    resolved[out] = av ^ bv
                else:
                    raise ValueError(op)
                pending.pop(out)
                progressed = True
        if not progressed:
            raise RuntimeError("Stalled simulation")
    return resolved


def read_output(resolved: dict[str, int]) -> int:
    """Read the concatenated value from wires that start with ``z``.

    Args:
        resolved: Simulation output from `simulate`.

    Returns:
        Decimal number formed by the ``z`` wires.
    """
    z_wires = sorted(
        (w for w in resolved if w.startswith("z")), key=lambda s: int(s[1:])
    )
    result = 0
    for i, wire in enumerate(z_wires):
        result |= (resolved[wire] & 1) << i
    return result


def collect_xy_wires(values: dict[str, int]) -> tuple[list[str], list[str]]:
    """Return sorted lists of ``x`` and ``y`` wire names by index.

    Args:
        values: Map of initial wire values used to locate ``x``/``y`` wires.

    Returns:
        Tuple containing (sorted x wire names, sorted y wire names).
    """
    x_wires = sorted(
        (name for name in values if name.startswith("x")), key=lambda n: int(n[1:])
    )
    y_wires = sorted(
        (name for name in values if name.startswith("y")), key=lambda n: int(n[1:])
    )
    return x_wires, y_wires


def find_swaps(
    base_values: dict[str, int], gates: dict[str, Gate]
) -> list[tuple[str, str]]:
    """Restore ripple-carry adder wiring by searching swapped gate outputs.

    Inspect the adder bit by bit and branch only on swaps implicated by the
    first structural mismatch. Search permits at most four disjoint swaps.

    Args:
        base_values: Initial inputs used to identify the adder's bit width.
        gates: Output-wire names mapped to their gate and input wires.

    Returns:
        Pairs of output-wire names whose gate definitions should be swapped.

    Raises:
        ValueError: If the circuit is incomplete, ambiguous, or not repairable
            within the four-swap limit.
    """
    x_wires, y_wires = collect_xy_wires(base_values)
    z_wires = collect_z_wires(gates)
    if not x_wires or len(x_wires) != len(y_wires) or len(z_wires) != len(x_wires) + 1:
        raise ValueError("expected a complete ripple-carry adder")

    def inspect(circuit: dict[str, Gate]) -> tuple[bool, list[tuple[str, str]]]:
        lookup: dict[tuple[str, frozenset[str]], str] = {}
        for output, (op, a, b) in circuit.items():
            key = (op, frozenset((a, b)))
            if key in lookup:
                raise ValueError("ambiguous duplicate gate")
            lookup[key] = output

        def gate(op: str, a: str, b: str) -> str | None:
            return lookup.get((op, frozenset((a, b))))

        def candidates(
            op: str, a: str, b: str, expected: str | None = None
        ) -> list[tuple[str, str]]:
            choices: set[tuple[str, str]] = set()
            for output, (kind, left, right) in circuit.items():
                if kind != op:
                    continue
                if a in (left, right):
                    other = right if left == a else left
                    if b in circuit and other in circuit and b != other:
                        choices.add((min(b, other), max(b, other)))
                if b in (left, right):
                    other = right if left == b else left
                    if a in circuit and other in circuit and a != other:
                        choices.add((min(a, other), max(a, other)))
                if output == expected:
                    for current in (a, b):
                        for wanted in (left, right):
                            if (
                                current in circuit
                                and wanted in circuit
                                and current != wanted
                            ):
                                choices.add(
                                    (min(current, wanted), max(current, wanted))
                                )
            return sorted(choices)

        # Bit zero is a half adder; subsequent bits require the incoming carry.
        carry = gate("AND", x_wires[0], y_wires[0])
        first = gate("XOR", x_wires[0], y_wires[0])
        if first is None or carry is None:
            raise ValueError("missing input gates")
        if first != z_wires[0]:
            return False, [(first, z_wires[0])]
        for index in range(1, len(x_wires)):
            propagate = gate("XOR", x_wires[index], y_wires[index])
            generate = gate("AND", x_wires[index], y_wires[index])
            if propagate is None or generate is None:
                raise ValueError("missing input gates")
            result = gate("XOR", propagate, carry)
            if result is None:
                return False, candidates("XOR", propagate, carry, z_wires[index])
            if result != z_wires[index]:
                return False, [(result, z_wires[index])]
            carry_part = gate("AND", propagate, carry)
            if carry_part is None:
                return False, candidates("AND", propagate, carry)
            next_carry = gate("OR", generate, carry_part)
            if next_carry is None:
                return False, candidates("OR", generate, carry_part)
            carry = next_carry
        if carry != z_wires[-1]:
            return False, [(carry, z_wires[-1])]
        return True, []

    seen: set[tuple[tuple[str, str], ...]] = set()

    def search(
        circuit: dict[str, Gate], swaps: tuple[tuple[str, str], ...]
    ) -> tuple[tuple[str, str], ...] | None:
        key = tuple(sorted((min(a, b), max(a, b)) for a, b in swaps))
        if key in seen:
            return None
        seen.add(key)
        valid, choices = inspect(circuit)
        if valid:
            return swaps
        if len(swaps) == 4:
            return None
        used = {wire for pair in swaps for wire in pair}
        for a, b in choices:
            if a == b or a in used or b in used or a not in circuit or b not in circuit:
                continue
            updated = circuit.copy()
            updated[a], updated[b] = updated[b], updated[a]
            result = search(updated, (*swaps, (a, b)))
            if result is not None:
                return result
        return None

    result = search(gates, ())
    if result is None:
        raise ValueError("could not repair ripple-carry adder with four swaps")
    return list(result)


def format_swaps(swaps: list[tuple[str, str]]) -> str:
    """Return the final string of sorted wire names joined by commas.

    Args:
        swaps: Swap pairs returned by ``find_swaps``.

    Returns:
        Comma-separated sorted wire names that were swapped.
    """
    wires = sorted({wire for pair in swaps for wire in pair})
    return ",".join(wires)


def solve_part_one(data: tuple[dict[str, int], dict[str, Gate]]) -> int:
    """Compute the output number shown on the ``z`` wires.

    Args:
        data: Tuple containing the initial wire values and gate definitions.

    Returns:
        Decimal number formed by the final ``z`` wire bits.
    """
    values, gates = data
    resolved = simulate(values, gates)
    return read_output(resolved)


def solve_part_two(data: tuple[dict[str, int], dict[str, Gate]]) -> str:
    """Identify swapped wire pairs and report their sorted names.

    Args:
        data: Tuple containing the initial wire values and gate definitions.

    Returns:
        Comma-separated sorted names of wires involved in swaps.
    """
    values, gates = data
    swaps = find_swaps(values, gates)
    return format_swaps(swaps)


class Puzzle(Solution[tuple[dict[str, int], dict[str, Gate]]]):
    def parse(self, text: str) -> tuple[dict[str, int], dict[str, Gate]]:
        return parse_input(text)

    def part1(self, data: tuple[dict[str, int], dict[str, Gate]]) -> int:
        return solve_part_one(data)

    def part2(self, data: tuple[dict[str, int], dict[str, Gate]]) -> str:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=24, title="Crossed Wires")
