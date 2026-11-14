"""Monkey Map -- Advent of Code 2022 Day 22."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from src.solution import Solution

Facing = int  # 0=right,1=down,2=left,3=up
Vec3 = tuple[int, int, int]


@dataclass
class CubeFace:
    """Describe a cube face discovered on the unfolded map.

    Attributes:
        grid_pos: Coordinate of the face on the unfolded grid.
        right: World vector pointing toward this face's right edge.
        down: World vector pointing toward this face's bottom edge.
        normal: World normal vector pointing out of this face.
        origin: World coordinate of the top-left corner of the face.
    """

    grid_pos: tuple[int, int]  # face coordinate in the unfolded net
    right: Vec3
    down: Vec3
    normal: Vec3
    origin: Vec3  # world coordinate of top-left corner


def parse_path(path_tokens: list[str]) -> list[str]:
    """Split the path string into numbers and turns."""
    result: list[str] = []
    num = ""
    for ch in path_tokens:
        if ch.isdigit():
            num += ch
        else:
            if num:
                result.append(num)
                num = ""
            result.append(ch)
    if num:
        result.append(num)
    return result


def wrap_flat(board: list[str], x: int, y: int, facing: Facing) -> tuple[int, int]:
    """Wrap on the flat map for part 1."""
    if facing == 0:  # right
        nx = next(i for i, ch in enumerate(board[y]) if ch != " ")
        return nx, y
    if facing == 2:  # left
        nx = max(i for i, ch in enumerate(board[y]) if ch != " ")
        return nx, y
    if facing == 1:  # down
        ny = next(i for i, row in enumerate(board) if len(row) > x and row[x] != " ")
        return x, ny
    # up
    ny = max(i for i, row in enumerate(board) if len(row) > x and row[x] != " ")
    return x, ny


def cross(a: Vec3, b: Vec3) -> Vec3:
    """Cross product of two 3D vectors with small integer components."""
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def rotate(vec: Vec3, axis: Vec3, sign: int) -> Vec3:
    """Rotate vec 90 degrees around axis (sign=1 clockwise with right-hand rule)."""
    if vec == axis or vec == (-axis[0], -axis[1], -axis[2]):
        return vec
    return cross(axis, vec) if sign == 1 else cross(vec, axis)


def build_cube(board: list[str], size: int) -> dict[tuple[int, int], CubeFace]:
    """Determine face orientations and positions by folding the net.

    Faces are assumed to occupy aligned, complete `size`-square regions of a
    connected cube net; the routine does not validate every possible bad net.
    """
    faces: dict[tuple[int, int], CubeFace] = {}
    height = len(board)
    width = max(len(row) for row in board)

    # Identify face positions
    available = []
    for fy in range(0, height, size):
        for fx in range(0, width, size):
            if fy < len(board) and fx < len(board[fy]) and board[fy][fx] != " ":
                available.append((fx // size, fy // size))

    start_face_pos = min(available, key=lambda p: (p[1], p[0]))
    faces[start_face_pos] = CubeFace(
        start_face_pos,
        (1, 0, 0),  # right
        (0, 1, 0),  # down
        (0, 0, 1),  # normal
        (0, 0, 0),  # origin
    )

    # Give each net face a 3D basis and origin by folding it around the shared
    # hinge of an already oriented neighbor.
    queue = [start_face_pos]
    while queue:
        fx, fy = queue.pop()
        face = faces[(fx, fy)]
        assert face is not None
        net_origin = face.origin
        for dx, dy, axis, sign in [
            (1, 0, face.down, 1),  # move right across down-axis hinge
            (-1, 0, face.down, -1),  # move left
            (0, 1, face.right, -1),  # move down across right-axis hinge
            (0, -1, face.right, 1),  # move up
        ]:
            npos = (fx + dx, fy + dy)
            if npos in available and npos not in faces:
                new_right = rotate(face.right, axis, sign)
                new_down = rotate(face.down, axis, sign)
                new_normal = rotate(face.normal, axis, sign)

                # Hinge line point (where the two faces touch)
                hinge_point = (
                    face.origin[0]
                    + (face.right[0] * max(dx, 0) + face.down[0] * max(dy, 0)) * size,
                    face.origin[1]
                    + (face.right[1] * max(dx, 0) + face.down[1] * max(dy, 0)) * size,
                    face.origin[2]
                    + (face.right[2] * max(dx, 0) + face.down[2] * max(dy, 0)) * size,
                )
                # Neighbor origin before folding (in the net)
                neighbor_net_origin = (
                    net_origin[0]
                    + face.right[0] * dx * size
                    + face.down[0] * dy * size,
                    net_origin[1]
                    + face.right[1] * dx * size
                    + face.down[1] * dy * size,
                    net_origin[2]
                    + face.right[2] * dx * size
                    + face.down[2] * dy * size,
                )

                def rotate_point(
                    point: Vec3, axis_vec: Vec3, pivot: Vec3, sgn: int
                ) -> Vec3:
                    """Rotate point 90 degrees around axis through pivot."""
                    px, py, pz = (
                        point[0] - pivot[0],
                        point[1] - pivot[1],
                        point[2] - pivot[2],
                    )
                    ax, ay, az = axis_vec
                    dot = px * ax + py * ay + pz * az
                    cross_vec = (
                        ay * pz - az * py,
                        az * px - ax * pz,
                        ax * py - ay * px,
                    )
                    rx = ax * dot + cross_vec[0] * sgn
                    ry = ay * dot + cross_vec[1] * sgn
                    rz = az * dot + cross_vec[2] * sgn
                    return (rx + pivot[0], ry + pivot[1], rz + pivot[2])

                new_origin = rotate_point(neighbor_net_origin, axis, hinge_point, sign)
                faces[npos] = CubeFace(
                    npos, new_right, new_down, new_normal, new_origin
                )
                queue.append(npos)
    return faces


def step_cube(
    faces: dict[tuple[int, int], CubeFace],
    normal_to_face: dict[Vec3, tuple[int, int]],
    center_lookup: dict[tuple[int, int, int], tuple[tuple[int, int], int, int]],
    size: int,
    x: int,
    y: int,
    facing: Facing,
) -> tuple[int, int, Facing]:
    """Move one step on the folded cube using 3D coordinates."""
    fx, fy = x // size, y // size
    face = faces[(fx, fy)]
    lx, ly = x % size, y % size

    # centers scaled by 2 to keep integer math (0.5 increments)
    wx = face.origin[0] * 2 + face.right[0] * (2 * lx + 1) + face.down[0] * (2 * ly + 1)
    wy = face.origin[1] * 2 + face.right[1] * (2 * lx + 1) + face.down[1] * (2 * ly + 1)
    wz = face.origin[2] * 2 + face.right[2] * (2 * lx + 1) + face.down[2] * (2 * ly + 1)

    if facing == 0:
        dir_vec = face.right
        edge_axis = face.down
        pivot = (
            face.origin[0] * 2
            + face.right[0] * (2 * size)
            + face.down[0] * (2 * ly + 1),
            face.origin[1] * 2
            + face.right[1] * (2 * size)
            + face.down[1] * (2 * ly + 1),
            face.origin[2] * 2
            + face.right[2] * (2 * size)
            + face.down[2] * (2 * ly + 1),
        )
    elif facing == 2:
        dir_vec = (-face.right[0], -face.right[1], -face.right[2])
        edge_axis = face.down
        pivot = (
            face.origin[0] * 2 + face.down[0] * (2 * ly + 1),
            face.origin[1] * 2 + face.down[1] * (2 * ly + 1),
            face.origin[2] * 2 + face.down[2] * (2 * ly + 1),
        )
    elif facing == 1:
        dir_vec = face.down
        edge_axis = face.right
        pivot = (
            face.origin[0] * 2
            + face.right[0] * (2 * lx + 1)
            + face.down[0] * (2 * size),
            face.origin[1] * 2
            + face.right[1] * (2 * lx + 1)
            + face.down[1] * (2 * size),
            face.origin[2] * 2
            + face.right[2] * (2 * lx + 1)
            + face.down[2] * (2 * size),
        )
    else:
        dir_vec = (-face.down[0], -face.down[1], -face.down[2])
        edge_axis = face.right
        pivot = (
            face.origin[0] * 2 + face.right[0] * (2 * lx + 1),
            face.origin[1] * 2 + face.right[1] * (2 * lx + 1),
            face.origin[2] * 2 + face.right[2] * (2 * lx + 1),
        )

    wx += dir_vec[0] * 2
    wy += dir_vec[1] * 2
    wz += dir_vec[2] * 2

    if (wx, wy, wz) in center_lookup:
        target_pos, nlx, nly = center_lookup[(wx, wy, wz)]
        target = faces[target_pos]
        moved_dir = dir_vec
    else:
        # The extrapolated center is off this face: rotate around the edge
        # hinge and map the resulting 3D center back to the neighboring face.
        sign = 1 if rotate(face.normal, edge_axis, 1) == dir_vec else -1
        rx = wx - pivot[0]
        ry = wy - pivot[1]
        rz = wz - pivot[2]
        ax, ay, az = edge_axis
        dot = rx * ax + ry * ay + rz * az
        cross_vec = (ay * rz - az * ry, az * rx - ax * rz, ax * ry - ay * rx)
        wxr = ax * dot + cross_vec[0] * sign + pivot[0]
        wyr = ay * dot + cross_vec[1] * sign + pivot[1]
        wzr = az * dot + cross_vec[2] * sign + pivot[2]
        target_pos, nlx, nly = center_lookup[(wxr, wyr, wzr)]
        target = faces[target_pos]
        moved_dir = rotate(dir_vec, edge_axis, sign)

    if moved_dir == target.right:
        nfacing = 0
    elif moved_dir == (-target.right[0], -target.right[1], -target.right[2]):
        nfacing = 2
    elif moved_dir == target.down:
        nfacing = 1
    else:
        nfacing = 3

    new_x = target_pos[0] * size + nlx
    new_y = target_pos[1] * size + nly
    return new_x, new_y, nfacing


def walk(
    board: list[str],
    path: list[str],
    wrap_func: Callable[[int, int, Facing], tuple[int, int] | tuple[int, int, Facing]],
    facing_update: bool = False,
) -> tuple[int, int, Facing]:
    """Execute the path using provided wrapping logic."""
    x = next(i for i, ch in enumerate(board[0]) if ch != " ")
    y = 0
    facing: Facing = 0
    for instr in path:
        if instr == "L":
            facing = (facing - 1) % 4
        elif instr == "R":
            facing = (facing + 1) % 4
        else:
            steps = int(instr)
            for _ in range(steps):
                if facing == 0:
                    nx, ny = x + 1, y
                elif facing == 1:
                    nx, ny = x, y + 1
                elif facing == 2:
                    nx, ny = x - 1, y
                else:
                    nx, ny = x, y - 1
                nf = facing
                if not (
                    0 <= ny < len(board)
                    and 0 <= nx < len(board[ny])
                    and board[ny][nx] != " "
                ):
                    result = wrap_func(x, y, facing)
                    if facing_update and len(result) == 3:
                        nx, ny, nf = result
                    elif not facing_update and len(result) == 2:
                        nx, ny = result
                    else:
                        raise ValueError("invalid wrapping result")
                if board[ny][nx] == "#":
                    break
                x, y, facing = nx, ny, nf
    return x, y, facing


def password(x: int, y: int, facing: Facing) -> int:
    """Compute the final password."""
    return 1000 * (y + 1) + 4 * (x + 1) + facing


type Data = tuple[list[str], list[str]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> tuple[list[str], list[str]]:
        """Return map lines and path instructions."""
        board_str, path_str = text.split("\n\n")
        board = board_str.splitlines()
        return board, list(path_str.strip())

    def part1(self, data: tuple[list[str], list[str]]) -> int:
        """Password using flat wrapping."""
        board, path = data
        parsed_path = parse_path(path)

        def flat_wrap(x: int, y: int, facing: Facing) -> tuple[int, int]:
            return wrap_flat(board, x, y, facing)

        x, y, facing = walk(board, parsed_path, flat_wrap)
        return password(x, y, facing)

    def part2(self, data: tuple[list[str], list[str]]) -> int:
        """Password when folding the board into a cube."""
        board, path = data
        parsed_path = parse_path(path)
        face_size = min(
            len(segment) for row in board for segment in row.split(" ") if segment
        )
        faces = build_cube(board, face_size)

        normal_to_face = {f.normal: pos for pos, f in faces.items()}
        center_lookup: dict[tuple[int, int, int], tuple[tuple[int, int], int, int]] = {}
        for fpos, f in faces.items():
            for i in range(face_size):
                for j in range(face_size):
                    wx = (
                        f.origin[0] * 2
                        + f.right[0] * (2 * i + 1)
                        + f.down[0] * (2 * j + 1)
                    )
                    wy = (
                        f.origin[1] * 2
                        + f.right[1] * (2 * i + 1)
                        + f.down[1] * (2 * j + 1)
                    )
                    wz = (
                        f.origin[2] * 2
                        + f.right[2] * (2 * i + 1)
                        + f.down[2] * (2 * j + 1)
                    )
                    center_lookup[(wx, wy, wz)] = (fpos, i, j)

        def cube_wrap(x: int, y: int, facing: Facing) -> tuple[int, int, Facing]:
            return step_cube(
                faces, normal_to_face, center_lookup, face_size, x, y, facing
            )

        x, y, facing = walk(board, parsed_path, cube_wrap, facing_update=True)
        return password(x, y, facing)


solution = Puzzle(year=2022, day=22, title="Monkey Map")
