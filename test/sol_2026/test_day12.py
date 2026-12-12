"""Unfathomable Workshop example."""

from pathlib import Path

import pytest

from src.sol_2026.day12 import deploy, mundane, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day12.txt"


def test_part1() -> None:
    assert (
        solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8")))
        == 19_472_200
    )


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) is None


def test_doorway_distances_match_a_tiled_floor_plan() -> None:
    rooms = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    layout, maze = rooms["T"]
    expanded = tuple(
        "".join(rooms[name][1][row] for name in room_row)
        for room_row in layout
        for row in range(len(maze))
    )
    doors = {name: mundane(floor) for name, (_, floor) in rooms.items()}
    compressed = deploy(layout, doors, len(maze))
    assert compressed == mundane(expanded)
    assert (
        min(
            cost
            for (_, x), paths in compressed.items()
            if x == 0
            for (_, dest_x), cost in paths.items()
            if dest_x == len(expanded) - 1
        )
        == 40
    )


def test_room_names_must_be_unique() -> None:
    room = 'Room "T":\n\nT\n\n.\n'
    with pytest.raises(ValueError, match="duplicate room"):
        solution.parse(room + "\n" + room)
