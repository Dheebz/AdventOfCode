"""Examples and grid orientation for the tangled airfield."""

from pathlib import Path

import pytest

from src.sol_2026.day06 import coordinates, locate, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2026/day06.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text(encoding="utf-8"))) == 6


def test_part2_example() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    assert locate(data, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7) == (12, 22)
    assert solution.part2(data) is None


@pytest.mark.parametrize("swap", [False, True])
@pytest.mark.parametrize("sx", [-1, 1])
@pytest.mark.parametrize("sy", [-1, 1])
def test_all_grid_orientations(swap: bool, sx: int, sy: int) -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    points = coordinates(data)

    def transform(light: int) -> tuple[int, int]:
        x, y = points[light][::-1] if swap else points[light]
        return sx * x + 15, sy * y - 7

    assert locate(
        data, {light: transform(light) for light in (1, 2, 3)}, 7
    ) == transform(7)


def test_reject_inconsistent_reference_lights() -> None:
    data = solution.parse(EXAMPLE.read_text(encoding="utf-8"))
    with pytest.raises(ValueError, match="reference lights"):
        locate(data, {1: (0, 0), 2: (20, 20), 3: (0, 1)}, 7)
