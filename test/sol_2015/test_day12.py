"""Day 12 JSON examples."""

from src.sol_2015.day12 import solution


def test_part1() -> None:
    assert solution.part1(solution.parse('[1,{"c":"red","b":2},3]')) == 6


def test_part2() -> None:
    assert solution.part2(solution.parse('[1,{"c":"red","b":2},3]')) == 4
    assert solution.part2(solution.parse('[1,"red",5]')) == 6
    assert solution.part2(solution.parse('{"red":5,"x":true}')) == 5
