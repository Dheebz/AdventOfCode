"""Device path examples."""

from pathlib import Path

from src.sol_2025.day11 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2025/day11.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 5


def test_part2() -> None:
    data = solution.parse(
        "svr: aaa bbb\naaa: fft\nfft: ccc\nbbb: tty\ntty: ccc\n"
        "ccc: ddd eee\nddd: hub\nhub: fff\neee: dac\ndac: fff\n"
        "fff: ggg hhh\nggg: out\nhhh: out"
    )
    assert solution.part2(data) == 2
