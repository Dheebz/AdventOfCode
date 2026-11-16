"""CRT timing and letter recognition."""

from pathlib import Path
from unittest.mock import patch

from src.sol_2022.day10 import render_crt, run_program, solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2022/day10.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 13140


def test_part2() -> None:
    program = solution.parse(EXAMPLE.read_text())
    _, pixels = run_program(program)
    assert render_crt(pixels) == [
        "##..##..##..##..##..##..##..##..##..##..",
        "###...###...###...###...###...###...###.",
        "####....####....####....####....####....",
        "#####.....#####.....#####.....#####.....",
        "######......######......######......####",
        "#######.......#######.......#######.....",
    ]
    glyph = (".##.", "#..#", "#..#", "####", "#..#", "#..#")
    pixels = list("".join((row + ".") * 8 for row in glyph))
    with patch("src.sol_2022.day10.run_program", return_value=(0, pixels)):
        assert solution.part2([]) == "A" * 8
