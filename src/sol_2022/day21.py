"""Monkey Math -- Advent of Code 2022 Day 21."""

from __future__ import annotations

from src.solution import Solution

type Expr = int | tuple[str, str, str]


def evaluate(
    name: str, monkeys: dict[str, Expr], ignore: str | None = None
) -> int | None:
    """Evaluate expression; return None if depends on ignore."""
    if name == ignore:
        return None
    expr = monkeys[name]
    if isinstance(expr, int):
        return expr
    left, op, right = expr
    l_val = evaluate(left, monkeys, ignore)
    r_val = evaluate(right, monkeys, ignore)
    if l_val is None or r_val is None:
        return None
    if op == "+":
        return l_val + r_val
    if op == "-":
        return l_val - r_val
    if op == "*":
        return l_val * r_val
    return l_val // r_val


def solve_for(name: str, target: int, monkeys: dict[str, Expr]) -> int:
    """Back-solve for the human value needed to reach the target.

    This follows one unknown branch at each expression and assumes the puzzle's
    inverse integer divisions are exact; it is not a general equation solver.
    """
    if name == "humn":
        return target
    expr = monkeys[name]
    if isinstance(expr, int):
        raise ValueError("cannot solve through a constant")
    left, op, right = expr
    l_val = evaluate(left, monkeys, ignore="humn")
    r_val = evaluate(right, monkeys, ignore="humn")
    if l_val is None:
        unknown, known, is_left = left, r_val, True
    else:
        unknown, known, is_left = right, l_val, False

    assert known is not None
    if op == "+":
        new_target = target - known
    elif op == "-":
        new_target = target + known if is_left else known - target
    elif op == "*":
        new_target = target // known
    else:  # "/"
        new_target = target * known if is_left else known // target
    return solve_for(unknown, new_target, monkeys)


type Data = dict[str, Expr]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> dict[str, Expr]:
        """Return mapping from monkey name to expression/value."""
        monkeys: dict[str, Expr] = {}
        for line in text.strip().splitlines():
            name, expr = line.split(": ")
            parts = expr.split()
            if len(parts) == 1:
                monkeys[name] = int(parts[0])
            else:
                monkeys[name] = (parts[0], parts[1], parts[2])
        return monkeys

    def part1(self, monkeys: dict[str, Expr]) -> int:
        """Value shouted by root."""
        result = evaluate("root", monkeys)
        if result is None:
            raise ValueError("root is unresolved")
        return result

    def part2(self, monkeys: dict[str, Expr]) -> int:
        """Human value needed so both sides of root match."""
        root = monkeys["root"]
        if isinstance(root, int):
            raise ValueError("root must be an expression")
        left, _, right = root
        l_val = evaluate(left, monkeys, ignore="humn")
        r_val = evaluate(right, monkeys, ignore="humn")
        if l_val is None and r_val is not None:
            return solve_for(left, r_val, monkeys)
        if r_val is None and l_val is not None:
            return solve_for(right, l_val, monkeys)
        raise ValueError("expected one unknown side")


solution = Puzzle(year=2022, day=21, title="Monkey Math")
