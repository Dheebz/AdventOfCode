"""Room checksum and decryption examples."""

from pathlib import Path

from src.sol_2016.day04 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2016/day04.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 1514


def test_part2() -> None:
    room = solution.parse("qzmt-zixmtkozy-ivhz-343[zimth]")[0]
    assert solution.decrypt(room) == "very encrypted name"
    assert solution.part2(solution.parse("northpole-object-storage-0[oetra]")) == 0
