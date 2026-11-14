import pytest

from src.sol_2018.day01 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse("+1\n-2\n+3\n+1")) == 3


@pytest.mark.parametrize(
    ("text", "expected"),
    [("+1\n-1", 0), ("+3\n+3\n+4\n-2\n-4", 10), ("-6\n+3\n+8\n+5\n-6", 5)],
)
def test_part2(text: str, expected: int) -> None:
    assert solution.part2(solution.parse(text)) == expected
