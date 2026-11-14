"""2015 Day 7: Some Assembly Required."""

from functools import cache

from src.solution import Solution

type Data = dict[str, tuple[str, ...]]
MASK = 0xFFFF


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        """Read circuit instructions, checking their shape and destinations."""
        circuit: Data = {}
        for number, line in enumerate(text.splitlines(), 1):
            parts = line.split()
            if len(parts) < 3 or parts[-2] != "->":
                raise ValueError(
                    f"line {number}: expected an instruction and destination"
                )
            expression, wire = tuple(parts[:-2]), parts[-1]
            valid = (
                len(expression) == 1
                or (len(expression) == 2 and expression[0] == "NOT")
                or (
                    len(expression) == 3
                    and expression[1] in {"AND", "OR", "LSHIFT", "RSHIFT"}
                )
            )
            operands = (
                expression
                if len(expression) == 1
                else (expression[1:] if len(expression) == 2 else expression[::2])
            )
            if (
                not valid
                or not wire.isascii()
                or not wire.isalpha()
                or not wire.islower()
            ):
                raise ValueError(f"line {number}: invalid instruction")
            if any(
                not (
                    operand.isascii()
                    and (
                        operand.isdecimal() or (operand.isalpha() and operand.islower())
                    )
                )
                for operand in operands
            ):
                raise ValueError(f"line {number}: invalid operand")
            if wire in circuit:
                raise ValueError(f"line {number}: duplicate wire {wire!r}")
            circuit[wire] = expression
        return circuit

    def signal(self, circuit: Data, target: str = "a") -> int:
        """Evaluate a wire lazily, caching dependencies and detecting cycles."""
        active: set[str] = set()

        @cache
        def value(token: str) -> int:
            if token.isdecimal():
                return int(token) & MASK
            if token in active:
                raise ValueError(f"cycle involving wire {token!r}")
            if token not in circuit:
                raise ValueError(f"undefined wire {token!r}")
            active.add(token)
            try:
                expr = circuit[token]
                if len(expr) == 1:
                    result = value(expr[0])
                elif len(expr) == 2:
                    result = ~value(expr[1])
                else:
                    left, op, right = expr
                    a, b = value(left), value(right)
                    if op == "AND":
                        result = a & b
                    elif op == "OR":
                        result = a | b
                    elif op == "LSHIFT":
                        result = a << b
                    else:
                        result = a >> b
                return result & MASK
            finally:
                active.remove(token)

        return value(target)

    def part1(self, data: Data) -> int:
        return self.signal(data)

    def part2(self, data: Data) -> int:
        circuit = data | {"b": (str(self.part1(data)),)}
        return self.signal(circuit)


solution = Puzzle(year=2015, day=7, title="Some Assembly Required")
