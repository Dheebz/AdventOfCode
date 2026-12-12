"""2026 Day 7: Lava Flows."""

from fractions import Fraction

from src.solution import Solution

type Point = tuple[Fraction, Fraction]
type Coefficients = dict[str, Fraction]
type Equation = tuple[Coefficients, Point]
type Data = tuple[Equation, ...]


def subtract_pivots(
    coefficients: Coefficients, point: Point, pivots: dict[str, Equation]
) -> Point:
    """Eliminate each variable already represented by a pivot equation."""
    x, y = point
    while available := coefficients.keys() & pivots.keys():
        variable = min(available)
        factor = coefficients.pop(variable)
        terms, (pivot_x, pivot_y) = pivots[variable]
        x -= factor * pivot_x
        y -= factor * pivot_y
        for name, value in terms.items():
            remainder = coefficients.get(name, Fraction(0)) - factor * value
            if remainder:
                coefficients[name] = remainder
            else:
                coefficients.pop(name, None)
    return x, y


def locate(data: Data, target: str) -> str | None:
    """Solve the target's two coordinates with the same sparse elimination."""
    zero = Fraction(0), Fraction(0)
    pivots: dict[str, Equation] = {}
    for coefficients, point in sorted(data, key=lambda equation: len(equation[0])):
        terms = coefficients.copy()
        x, y = subtract_pivots(terms, point, pivots)
        if not terms:
            if x or y:
                raise ValueError("inconsistent location instructions")
            continue
        variable = min(terms)
        divisor = terms.pop(variable)
        pivots[variable] = (
            {name: value / divisor for name, value in terms.items()},
            (x / divisor, y / divisor),
        )

    terms = {target: Fraction(1)}
    x, y = subtract_pivots(terms, zero, pivots)
    if terms:
        return None
    return f"{-x},{-y}"


class Puzzle(Solution[Data]):
    """Resolve positions from anchors, offsets, and midpoints."""

    def parse(self, text: str) -> Data:
        """Write each location rule as a linear equation for both axes."""
        equations: list[Equation] = []
        for line in text.splitlines():
            match line.split():
                case [name, "is", "at", coordinates]:
                    terms = {name: Fraction(1)}
                    x, y = coordinates.split(",")
                    point = Fraction(int(x)), Fraction(int(y))
                case [name, "is", coordinates, "from", reference]:
                    terms = {name: Fraction(1)}
                    terms[reference] = terms.get(reference, Fraction(0)) - 1
                    x, y = coordinates.split(",")
                    point = Fraction(int(x)), Fraction(int(y))
                case [name, "is", "between", first, "and", second]:
                    terms = {name: Fraction(2)}
                    for reference in (first, second):
                        terms[reference] = terms.get(reference, Fraction(0)) - 1
                    point = Fraction(0), Fraction(0)
                case _:
                    raise ValueError(f"invalid location instruction: {line!r}")
            equations.append(
                ({name: value for name, value in terms.items() if value}, point)
            )
        return tuple(equations)

    def part1(self, data: Data) -> str | None:
        """Find the coordinates of the shovel."""
        return locate(data, "SHOVEL")

    def part2(self, data: Data) -> str | None:
        """Find the coordinates of the location marked X."""
        return locate(data, "X")


solution = Puzzle(year=2026, day=7, title="Lava Flows")
