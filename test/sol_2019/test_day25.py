from src.sol_2019.day25 import solution


def test_part1() -> None:
    text = "A loud voice says you should be typing 12345 on the keypad."
    program = [number for char in text for number in (104, ord(char))] + [99]
    assert solution.part1(program) == 12345


def test_part2() -> None:
    assert solution.part2([99]) is None


def test_room_description() -> None:
    text = (
        "== Observatory ==\nA room.\n\nDoors here lead:\n- north\n- west\n"
        "\nItems here:\n- coin\n\nCommand?\n"
    )
    assert solution.room(text) == ("Observatory", ["north", "west"], ["coin"])
