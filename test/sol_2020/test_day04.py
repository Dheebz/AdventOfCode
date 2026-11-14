from pathlib import Path

from src.sol_2020.day04 import solution

EXAMPLE = Path(__file__).resolve().parents[2] / "examples/2020/day04.txt"


def test_part1() -> None:
    assert solution.part1(solution.parse(EXAMPLE.read_text())) == 2


def test_part2() -> None:
    assert solution.part2(solution.parse(EXAMPLE.read_text())) == 2
    text = "byr:2003 iyr:2015 eyr:2025 hgt:190in hcl:#123abc ecl:brn pid:123456789"
    assert solution.part2(solution.parse(text)) == 0
