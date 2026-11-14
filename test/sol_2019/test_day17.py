from src.sol_2019.day17 import solution


def test_part1() -> None:
    text = (
        "..#..........\n..#..........\n#######...###\n"
        "#.#...#...#.#\n#############\n..#...#...#..\n..#####...^..\n"
    )
    assert solution.alignment(solution.map_text(text)[0]) == 76


def test_part2() -> None:
    path = ("R", "8", "R", "8", "R", "4", "R", "4", "R", "8", "L", "6", "L", "2")
    main, a, b, c = solution.compress(path)
    routines = dict(zip("ABC", (a, b, c), strict=True))
    assert (
        tuple(",".join(routines[letter] for letter in main.split(",")).split(","))
        == path
    )
    assert all(len(routine) <= 20 for routine in (main, a, b, c))
