"""Amphipod -- Advent of Code 2021 Day 23."""

from __future__ import annotations

import heapq
from collections.abc import Iterable

from src.solution import Solution

Hall = tuple[str, ...]
Rooms = tuple[tuple[str, ...], ...]
State = tuple[Hall, Rooms]

ENERGY = {"A": 1, "B": 10, "C": 100, "D": 1000}
ROOM_POSITIONS = [2, 4, 6, 8]
HALL_SPOTS = [0, 1, 3, 5, 7, 9, 10]


def parse_input(raw: str) -> list[list[str]]:
    """Parse the burrow layout from the input.

    Args:
        raw: Text defining the hallway and room contents.

    Returns:
        List of rooms (columns) with contents from top to bottom.
    """
    lines = [line.strip() for line in raw.strip().splitlines() if line.strip()]
    room_rows = [[ch for ch in line if ch in "ABCD"] for line in lines[2:-1]]
    rooms = [list(col) for col in zip(*room_rows, strict=False)]
    return rooms


def build_state(room_rows: list[list[str]]) -> State:
    """Convert room rows into the canonical state representation.

    Args:
        room_rows: Rows of amphipod labels for each room.

    Returns:
        Tuple containing the hallway and room tuples.
    """
    hall: Hall = tuple("." for _ in range(11))
    rooms: Rooms = tuple(tuple(row) for row in room_rows)
    return hall, rooms


def path_clear(hall: Hall, start: int, end: int) -> bool:
    """Check whether the hallway path between two positions is empty.

    Args:
        hall: Current hallway state.
        start: Hallway position to move from.
        end: Hallway position to move toward.

    Returns:
        True if every position between `start` and `end` is empty.
    """
    step = 1 if end > start else -1
    for pos in range(start + step, end + step, step):
        if hall[pos] != ".":
            return False
    return True


def room_ready(room: tuple[str, ...], target: str) -> bool:
    """Determine whether a room can accept the specified amphipod.

    Args:
        room: Current room contents top-to-bottom.
        target: Amphipod type that wants to enter.

    Returns:
        True when the room contains only empty spaces or the target type.
    """
    return all(ch in (".", target) for ch in room)


def top_occupant(room: tuple[str, ...]) -> tuple[int, str] | None:
    """Find the topmost amphipod in a room.

    Args:
        room: Room contents top-to-bottom.

    Returns:
        Tuple of depth and amphipod symbol, or None if empty.
    """
    for idx, ch in enumerate(room):
        if ch != ".":
            return idx, ch
    return None


def moves_from_hall(state: State) -> Iterable[tuple[int, State]]:
    """Yield moves where amphipods enter their target room from the hallway.

    Args:
        state: Current hallway and room configuration.

    Yields:
        Tuples of (energy cost, next state) for valid hallway-to-room moves.
    """
    hall, rooms = state
    for pos, amph in enumerate(hall):
        if amph == ".":
            continue
        room_idx = ord(amph) - ord("A")
        room = list(rooms[room_idx])
        doorway = ROOM_POSITIONS[room_idx]
        if not path_clear(hall, pos, doorway):
            continue
        if not room_ready(tuple(room), amph):
            continue
        try:
            depth = max(i for i, ch in enumerate(room) if ch == ".")
        except ValueError:
            # room full
            continue
        steps = abs(pos - doorway) + depth + 1
        cost = steps * ENERGY[amph]
        room[depth] = amph
        new_hall = list(hall)
        new_hall[pos] = "."
        new_rooms = list(rooms)
        new_rooms[room_idx] = tuple(room)
        yield cost, (tuple(new_hall), tuple(new_rooms))


def moves_from_rooms(state: State) -> Iterable[tuple[int, State]]:
    """Yield moves where amphipods exit rooms into the hallway.

    Args:
        state: Current hallway and room configuration.

    Yields:
        Tuples of (energy cost, next state) for valid room-to-hall moves.
    """
    hall, rooms = state
    for idx, room in enumerate(rooms):
        occupant = top_occupant(room)
        if occupant is None:
            continue
        depth, amph = occupant
        target_char = chr(ord("A") + idx)
        if amph == target_char and all(ch == target_char for ch in room[depth:]):
            continue
        doorway = ROOM_POSITIONS[idx]
        for dest in HALL_SPOTS:
            if hall[dest] != ".":
                continue
            if not path_clear(hall, doorway, dest):
                continue
            steps = abs(dest - doorway) + depth + 1
            cost = steps * ENERGY[amph]
            new_hall = list(hall)
            new_hall[dest] = amph
            new_room = list(room)
            new_room[depth] = "."
            new_rooms = list(rooms)
            new_rooms[idx] = tuple(new_room)
            yield cost, (tuple(new_hall), tuple(new_rooms))


def organize(start: State) -> int:
    """Find the minimum energy required to organize the amphipods.

    Args:
        start: Initial state with hallway and rooms.

    Returns:
        Minimum total energy cost to reach the organized goal state.
    """
    depth = len(start[1][0])
    goal_rooms: Rooms = tuple(
        tuple(chr(ord("A") + i) for _ in range(depth)) for i in range(4)
    )
    goal: State = (tuple("." for _ in range(11)), goal_rooms)

    pq: list[tuple[int, State]] = [(0, start)]
    best: dict[State, int] = {start: 0}
    while pq:
        cost, state = heapq.heappop(pq)
        if state == goal:
            return cost
        if cost != best.get(state, float("inf")):
            continue
        # moves from hallway into rooms have priority
        for move_cost, next_state in moves_from_hall(state):
            new_cost = cost + move_cost
            if new_cost < best.get(next_state, float("inf")):
                best[next_state] = new_cost
                heapq.heappush(pq, (new_cost, next_state))
        for move_cost, next_state in moves_from_rooms(state):
            new_cost = cost + move_cost
            if new_cost < best.get(next_state, float("inf")):
                best[next_state] = new_cost
                heapq.heappush(pq, (new_cost, next_state))
    raise ValueError("no solution found")


def solve_part_one(initial_rooms: list[list[str]]) -> int:
    """Calculate least energy to organize the amphipods for part one.

    Args:
        initial_rooms: Parsed room rows (2 deep).

    Returns:
        Minimum energy required to organize when rooms are two rows deep.
    """
    start = build_state([list(room) for room in initial_rooms])
    return organize(start)


def solve_part_two(initial_rooms: list[list[str]]) -> int:
    """Calculate least energy for the unfolded burrow in part two.

    Args:
        initial_rooms: Parsed room rows (2 deep) before unfolding.

    Returns:
        Minimum energy to organize using the expanded room depth.
    """
    insert = [["D", "C", "B", "A"], ["D", "B", "A", "C"]]
    expanded_rows = []
    expanded_rows.append([room[0] for room in initial_rooms])
    expanded_rows.extend(insert)
    expanded_rows.append([room[1] for room in initial_rooms])
    rooms = [list(col) for col in zip(*expanded_rows, strict=False)]
    start = build_state(rooms)
    return organize(start)


class Puzzle(Solution[list[list[str]]]):
    def parse(self, text: str) -> list[list[str]]:
        """Parse the burrow layout from the input."""
        return parse_input(text)

    def part1(self, data: list[list[str]]) -> int:
        """Calculate least energy to organize the amphipods for part one."""
        return solve_part_one(data)

    def part2(self, data: list[list[str]]) -> int:
        """Calculate least energy for the unfolded burrow in part two."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=23, title="Amphipod")
