import pytest

from src.sol_2018.day20 import solution


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("^WNE$", 3),
        ("^ENWWW(NEEE|SSE(EE|N))$", 10),
        ("^ENNWSWW(NEWS|)SSSEEN(WNSE|)EE(SWEN|)NNN$", 18),
    ],
)
def test_part1(text: str, expected: int) -> None:
    assert solution.part1(solution.parse(text)) == expected


def test_part2() -> None:
    assert solution.part2(solution.parse("^" + "N" * 1001 + "$")) == 2
