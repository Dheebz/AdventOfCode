"""2020 Day 18: Operation Order."""

import re

from src.solution import Solution


class Puzzle(Solution[list[str]]):
    def parse(self, text: str) -> list[str]:
        lines = text.splitlines()
        if any(not line or set(line) - set("0123456789+*() ") for line in lines):
            raise ValueError("invalid arithmetic expression")
        return lines

    def evaluate(self, text: str, *, addition_first: bool) -> int:
        """Evaluate one expression with the selected puzzle precedence rule."""
        tokens = re.findall(r"\d+|[+*()]", text)
        position = 0

        def expression(minimum: int) -> int:
            nonlocal position
            if position >= len(tokens):
                raise ValueError("incomplete expression")
            token = tokens[position]
            position += 1
            if token == "(":
                result = expression(0)
                if position >= len(tokens) or tokens[position] != ")":
                    raise ValueError("unclosed parenthesis")
                position += 1
            elif token.isdecimal():
                result = int(token)
            else:
                raise ValueError("expected a number")
            while position < len(tokens) and tokens[position] in {"+", "*"}:
                op = tokens[position]
                precedence = 2 if addition_first and op == "+" else 1
                if precedence < minimum:
                    break
                position += 1
                # Raising the minimum precedence makes operators of equal
                # precedence associate left-to-right in both puzzle modes.
                right = expression(precedence + 1)
                result = result + right if op == "+" else result * right
            return result

        result = expression(0)
        if position != len(tokens):
            raise ValueError("unexpected expression token")
        return result

    def part1(self, data: list[str]) -> int:
        return sum(self.evaluate(line, addition_first=False) for line in data)

    def part2(self, data: list[str]) -> int:
        return sum(self.evaluate(line, addition_first=True) for line in data)


solution = Puzzle(year=2020, day=18, title="Operation Order")
