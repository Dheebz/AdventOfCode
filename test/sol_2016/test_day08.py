"""Screen operation and letter decoding examples."""

from pathlib import Path

from src.sol_2016.day08 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day08.txt"


def test_part1() -> None:
    assert (
        sum(
            sum(row)
            for row in solution.display(solution.parse(EXAMPLE.read_text()), 7, 3)
        )
        == 6
    )
    assert solution.part1(solution.parse("rect 3x2")) == 6


def test_part2() -> None:
    # Blank separators and repeated E glyphs exercise all ten character slots.
    glyph = ("####", "#...", "###.", "#...", "#...", "####")
    # Decode using a direct display fixture, independent of command construction.
    from unittest.mock import patch

    screen = [
        [c == "#" for c in "".join(row + "." for _ in range(10))] for row in glyph
    ]
    with patch.object(type(solution), "display", return_value=screen):
        assert solution.part2([]) == "E" * 10
