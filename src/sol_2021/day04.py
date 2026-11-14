"""Giant Squid -- Advent of Code 2021 Day 4."""

from __future__ import annotations

from src.solution import Solution

Board = list[list[int]]
DrawsAndBoards = tuple[list[int], list[Board]]


def parse_input(raw: str) -> DrawsAndBoards:
    """Parse the drawn numbers and bingo boards from the input.

    Args:
        raw: Input text containing the draw order followed by board grids.

    Returns:
        Tuple of draw list and list of bingo boards.
    """
    sections = raw.strip().split("\n\n")
    draws = [int(x) for x in sections[0].split(",")]
    boards: list[Board] = []
    for block in sections[1:]:
        board = [[int(x) for x in line.split()] for line in block.splitlines()]
        boards.append(board)
    return draws, boards


def mark_board(board: Board, called: int) -> None:
    """Mark the called number on the board by replacing it with ``-1``.

    Args:
        board: Board to mutate.
        called: Number that has been drawn.
    """
    for row in board:
        for i, value in enumerate(row):
            if value == called:
                row[i] = -1


def is_winner(board: Board) -> bool:
    """Check whether the board has a completed row or column.

    Args:
        board: Board to evaluate.

    Returns:
        True if any row or column is fully marked, False otherwise.
    """
    size = len(board)
    for row in board:
        if all(value == -1 for value in row):
            return True
    for col in range(size):
        if all(board[row][col] == -1 for row in range(size)):
            return True
    return False


def board_score(board: Board, called: int) -> int:
    """Calculate the score of a winning bingo board.

    Args:
        board: Winning board.
        called: Last number that was called.

    Returns:
        Sum of unmarked values multiplied by the last called number.
    """
    return sum(value for row in board for value in row if value != -1) * called


def solve_part_one(data: DrawsAndBoards) -> int:
    """Determine the score of the first board that wins.

    Args:
        data: Parsed draw order and boards.

    Returns:
        Score of the first winning board.
    """
    draws, boards = data
    boards = [[row[:] for row in board] for board in boards]
    for number in draws:
        for board in boards:
            mark_board(board, number)
        for board in boards:
            if is_winner(board):
                return board_score(board, number)
    raise ValueError("no winner")


def solve_part_two(data: DrawsAndBoards) -> int:
    """Determine the score of the last board that wins.

    Args:
        data: Parsed draw order and boards.

    Returns:
        Score of the final winning board.
    """
    draws, boards = data
    boards = [[row[:] for row in board] for board in boards]
    won = set()
    last_score = None
    for number in draws:
        for idx, board in enumerate(boards):
            if idx in won:
                continue
            mark_board(board, number)
            if is_winner(board):
                won.add(idx)
                last_score = board_score(board, number)
    if last_score is None:
        raise ValueError("no winning board")
    return last_score


class Puzzle(Solution[DrawsAndBoards]):
    def parse(self, text: str) -> DrawsAndBoards:
        """Parse the drawn numbers and bingo boards from the input."""
        return parse_input(text)

    def part1(self, data: DrawsAndBoards) -> int:
        """Determine the score of the first board that wins."""
        return solve_part_one(data)

    def part2(self, data: DrawsAndBoards) -> int:
        """Determine the score of the last board that wins."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=4, title="Giant Squid")
