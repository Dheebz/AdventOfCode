"""2025 Day 6: Trash Compactor."""

from math import prod

from src.solution import Solution

type Data = list[str]


class Puzzle(Solution[Data]):
    """Evaluate worksheet problems in horizontal and vertical notation."""

    def parse(self, text: str) -> Data:
        """Read worksheet rows while preserving significant column spacing."""
        lines = text.splitlines()
        if len(lines) < 2 or any(not line.strip() for line in lines):
            raise ValueError("expected a worksheet with numbers and operations")
        if any(set(line) - set("0123456789 ") for line in lines[:-1]) or set(
            lines[-1]
        ) - set("+* "):
            raise ValueError("invalid worksheet characters")
        return lines

    def part1(self, data: Data) -> int:
        """Evaluate numbers read horizontally under each operator."""
        rows = [line.split() for line in data]
        operators = rows[-1]
        if not operators or any(len(row) != len(operators) for row in rows[:-1]):
            raise ValueError("mismatched worksheet columns")
        return sum(
            (sum(values) if op == "+" else prod(values))
            for op, values in (
                (op, [int(row[i]) for row in rows[:-1]])
                for i, op in enumerate(operators)
            )
        )

    def part2(self, data: Data) -> int:
        """Evaluate numbers read vertically within blank-separated problems."""
        width = max(map(len, data))
        rows = [line.ljust(width) for line in data]
        # A fully blank column separates problems; pad short rows so that
        # trailing spaces do not shift a problem's vertical digit columns.
        segments = []
        start = None
        for x in range(width + 1):
            blank = x == width or all(row[x] == " " for row in rows)
            if not blank and start is None:
                start = x
            elif blank and start is not None:
                segments.append((start, x))
                start = None
        total = 0
        for start, end in segments:
            operators = rows[-1][start:end].strip()
            if operators not in {"+", "*"}:
                raise ValueError("expected one operator per problem")
            values = []
            for x in range(start, end):
                digits = "".join(row[x] for row in rows[:-1]).strip().replace(" ", "")
                if digits:
                    values.append(int(digits))
            if not values:
                raise ValueError("problem contains no numbers")
            total += sum(values) if operators == "+" else prod(values)
        return total


solution = Puzzle(year=2025, day=6, title="Trash Compactor")
