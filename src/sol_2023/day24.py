"""2023 Day 24: Never Tell Me The Odds."""

from __future__ import annotations

from fractions import Fraction

from src.solution import Solution

Hail = tuple[int, int, int, int, int, int]


def parse_input(raw: str) -> list[Hail]:
    """Return hailstones as position and velocity tuples."""
    stones: list[Hail] = []
    for line in raw.strip().splitlines():
        pos_str, vel_str = line.split(" @ ")
        x, y, z = (int(v) for v in pos_str.split(", "))
        vx, vy, vz = (int(v) for v in vel_str.split(", "))
        stones.append((x, y, z, vx, vy, vz))
    return stones


def intersects_2d(a: Hail, b: Hail, lo: int, hi: int) -> bool:
    """Check if two hailstones intersect within the square in future."""
    (x1, y1, _, vx1, vy1, _) = a
    (x2, y2, _, vx2, vy2, _) = b
    denom = vx1 * vy2 - vy1 * vx2
    if denom == 0:
        return False
    t1 = Fraction((x2 - x1) * vy2 - (y2 - y1) * vx2, denom)
    t2 = Fraction((x2 - x1) * vy1 - (y2 - y1) * vx1, denom)
    if t1 <= 0 or t2 <= 0:
        return False
    px = x1 + vx1 * t1
    py = y1 + vy1 * t1
    return lo <= px <= hi and lo <= py <= hi


def cross(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    """Cross product of two 3D vectors."""
    ax, ay, az = a
    bx, by, bz = b
    return (ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx)


def solve_part_one(stones: list[Hail]) -> int:
    """Count intersections within the test area."""
    area_lo = 200000000000000
    area_hi = 400000000000000
    total = 0
    for i, a in enumerate(stones):
        for b in stones[i + 1 :]:
            if intersects_2d(a, b, area_lo, area_hi):
                total += 1
    return total


def solve_part_two(stones: list[Hail]) -> int:
    """Sum rock start coordinates by solving a 9-by-9 linear system.

    The input's first three hailstones must provide enough independent
    equations; this routine does not validate the result against later stones.
    Fractions keep elimination exact despite large positions and velocities.
    """
    # Unknowns: rx, ry, rz, vx, vy, vz, kx, ky, kz where k = r x v
    # For each hailstone p,u: k - r x u - p x v + p x u = 0
    unknowns = 9
    stones_sample = stones[:3]
    matrix: list[list[Fraction]] = []
    for p_x, p_y, p_z, v_x, v_y, v_z in stones_sample:
        u = (v_x, v_y, v_z)
        # cross(r, u) components
        # (ry*u_z - rz*u_y, rz*u_x - rx*u_z, rx*u_y - ry*u_x)
        cu = (
            (0, u[2], -u[1]),  # coefficients for rx, ry, rz
            (-u[2], 0, u[0]),
            (u[1], -u[0], 0),
        )
        # cross(p, v) components: (py*vz - pz*vy, pz*vx - px*vz, px*vy - py*vx)
        cpv = (
            (0, -p_z, p_y),  # coefficients for vx, vy, vz
            (p_z, 0, -p_x),
            (-p_y, p_x, 0),
        )
        const = cross((p_x, p_y, p_z), u)
        for comp in range(3):
            row = [Fraction(0) for _ in range(unknowns)]
            # k components
            row[6 + comp] = Fraction(1)
            # -r x u
            row[0] -= cu[comp][0]
            row[1] -= cu[comp][1]
            row[2] -= cu[comp][2]
            # -p x v
            row[3] -= cpv[comp][0]
            row[4] -= cpv[comp][1]
            row[5] -= cpv[comp][2]
            rhs = Fraction(-const[comp])
            matrix.append(row + [rhs])

    # Gaussian elimination
    m = matrix
    for col in range(unknowns):
        pivot = None
        for row in range(col, len(m)):
            if m[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            continue
        m[col], m[pivot] = m[pivot], m[col]
        factor = m[col][col]
        m[col] = [v / factor for v in m[col]]
        for row in range(len(m)):
            if row == col:
                continue
            factor = m[row][col]
            if factor == 0:
                continue
            m[row] = [rv - factor * cv for rv, cv in zip(m[row], m[col], strict=False)]

    rx, ry, rz = (m[i][-1] for i in range(3))
    return int(rx + ry + rz)


type Data = list[Hail]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2023, day=24, title="Never Tell Me The Odds")
