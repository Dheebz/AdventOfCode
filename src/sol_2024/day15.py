"""Advent of Code 2024 Day 15: Warehouse Woes."""

from __future__ import annotations

from src.solution import Solution

Point = tuple[int, int]

State = tuple[set[Point], set[Point], Point, int, int]

Data = tuple[list[str], str]


def parse_input(raw: str) -> Data:
    """Parse the warehouse layout and movement sequence.

    Args:
        raw: Input text containing the grid and move list separated by a blank line.

    Returns:
        Tuple containing the grid lines and the concatenated moves string.
    """
    sections = raw.strip().split("\n\n")
    grid_lines = sections[0].splitlines()
    moves = "".join(sections[1].splitlines())
    return grid_lines, moves


def build_state(grid_lines: list[str], expand: bool = False) -> State:
    """Build the simulation state from grid lines.

    Args:
        grid_lines: List of grid rows.
        expand: Whether to double the width for the wide warehouse.

    Returns:
        Tuple containing boxes, walls, robot position, grid width, and height.
    """
    lines = grid_lines
    if expand:
        new_lines: list[str] = []
        for line in grid_lines:
            expanded = (
                line.replace("#", "##")
                .replace("O", "[]")
                .replace(".", "..")
                .replace("@", "@.")
            )
            new_lines.append(expanded)
        lines = new_lines

    boxes: set[Point] = set()
    walls: set[Point] = set()
    robot: Point = (0, 0)
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch == "#":
                walls.add((x, y))
            elif ch == "O":
                boxes.add((x, y))
            elif ch == "[":
                boxes.add((x, y))
            elif ch == "@":
                robot = (x, y)

    width = len(lines[0])
    height = len(lines)
    return boxes, walls, robot, width, height


DIRS = {"^": (0, -1), "v": (0, 1), "<": (-1, 0), ">": (1, 0)}


def simulate_part_one(state: State, moves: str) -> set[Point]:
    """Run the original simulation, treating each box as single-tile.

    Args:
        state: Tuple with current boxes, walls, robot position, width, and height.
        moves: Movement string from the parsed input.

    Returns:
        Set of boxes after performing the move sequence.
    """
    boxes, walls, robot, _, _ = state
    boxes = set(boxes)
    rx, ry = robot
    for move in moves:
        dx, dy = DIRS[move]
        nx, ny = rx + dx, ry + dy
        if (nx, ny) in walls:
            continue
        if (nx, ny) not in boxes:
            rx, ry = nx, ny
            continue
        # push chain of boxes
        cx, cy = nx, ny
        while (cx, cy) in boxes:
            cx += dx
            cy += dy
        if (cx, cy) in walls:
            continue
        # shift boxes
        while (cx, cy) != (nx, ny):
            px, py = cx - dx, cy - dy
            boxes.remove((px, py))
            boxes.add((cx, cy))
            cx, cy = px, py
        rx, ry = nx, ny
    return boxes


def box_for_cell(cell: Point, boxes: set[Point]) -> Point | None:
    """Identify the box occupying or touching a cell.

    Args:
        cell: Target coordinate to inspect.
        boxes: Set of box edge positions.

    Returns:
        The coordinate of the box's left edge if one occupies or straddles `cell`.
    """
    if cell in boxes:
        return cell
    left = (cell[0] - 1, cell[1])
    if left in boxes:
        return left
    return None


def simulate_part_two(state: State, moves: str) -> set[Point]:
    """Run the expanded simulation with wide boxes.

    Args:
        state: Tuple with box positions, walls, robot location, width, and height.
        moves: Movement string for the robot.

    Returns:
        Set of boxes after executing the expanded rules.
    """
    boxes, walls, robot, _, _ = state
    boxes = set(boxes)  # left edges only
    rx, ry = robot
    for move in moves:
        dx, dy = DIRS[move]
        nx, ny = rx + dx, ry + dy
        if (nx, ny) in walls:
            continue
        target_box = box_for_cell((nx, ny), boxes)
        if target_box is None:
            rx, ry = nx, ny
            continue

        if dy == 0:  # horizontal push
            chain: list[Point] = [target_box]
            cx = target_box[0] + (2 if dx == 1 else -1)
            cy = target_box[1]
            while True:
                cell = (cx, cy)
                if cell in walls:
                    chain = []
                    break
                b = box_for_cell(cell, boxes)
                if b is None:
                    break
                chain.append(b)
                cx = b[0] + (2 if dx == 1 else -1)
            if not chain:
                continue
            for bx, by in reversed(chain):
                boxes.remove((bx, by))
                boxes.add((bx + dx, by))
            rx, ry = nx, ny
        else:  # vertical push
            # One wide box can overlap two boxes above or below. Discover the
            # entire dependent set first; any wall cancels the push atomically.
            queue: list[Point] = [target_box]
            move_boxes: set[Point] = {target_box}
            blocked = False
            while queue and not blocked:
                bx, by = queue.pop()
                for ox in (0, 1):
                    cell = (bx + ox, by + dy)
                    if cell in walls:
                        blocked = True
                        break
                    neighbor_box = box_for_cell(cell, boxes)
                    if neighbor_box is not None and neighbor_box not in move_boxes:
                        move_boxes.add(neighbor_box)
                        queue.append(neighbor_box)
            if blocked:
                continue
            boxes.difference_update(move_boxes)
            boxes.update((bx, by + dy) for bx, by in move_boxes)
            rx, ry = nx, ny
    return boxes


def gps_sum(boxes: set[Point]) -> int:
    """Compute the GPS sum for a set of boxes.

    Args:
        boxes: Set of box coordinates.

    Returns:
        Sum of ``100*y + x`` for each box coordinate.
    """
    return sum(100 * y + x for x, y in boxes)


def solve_part_one(data: Data) -> int:
    """Compute the GPS sum for part one.

    Args:
        data: Tuple containing grid lines and the move string.

    Returns:
        GPS sum after running the standard simulation.
    """
    grid_lines, moves = data
    state = build_state(grid_lines, expand=False)
    final_boxes = simulate_part_one(state, moves)
    return gps_sum(final_boxes)


def solve_part_two(data: Data) -> int:
    """Compute the GPS sum for the expanded warehouse in part two.

    Args:
        data: Tuple containing grid lines and the move string.

    Returns:
        GPS sum after running the expanded simulation.
    """
    grid_lines, moves = data
    state = build_state(grid_lines, expand=True)
    final_boxes = simulate_part_two(state, moves)
    return gps_sum(final_boxes)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=15, title="Warehouse Woes")
