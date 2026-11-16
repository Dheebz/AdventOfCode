"""Operations for the six-register device used in 2018 puzzles."""

from collections.abc import Callable

type Op = Callable[[list[int], int, int], int]
OPS: dict[str, Op] = {
    "addr": lambda r, a, b: r[a] + r[b],
    "addi": lambda r, a, b: r[a] + b,
    "mulr": lambda r, a, b: r[a] * r[b],
    "muli": lambda r, a, b: r[a] * b,
    "banr": lambda r, a, b: r[a] & r[b],
    "bani": lambda r, a, b: r[a] & b,
    "borr": lambda r, a, b: r[a] | r[b],
    "bori": lambda r, a, b: r[a] | b,
    "setr": lambda r, a, b: r[a],
    "seti": lambda r, a, b: a,
    "gtir": lambda r, a, b: int(a > r[b]),
    "gtri": lambda r, a, b: int(r[a] > b),
    "gtrr": lambda r, a, b: int(r[a] > r[b]),
    "eqir": lambda r, a, b: int(a == r[b]),
    "eqri": lambda r, a, b: int(r[a] == b),
    "eqrr": lambda r, a, b: int(r[a] == r[b]),
}


def apply(name: str, registers: list[int], a: int, b: int, c: int) -> None:
    """Execute a device operation, writing its result to register `c`.

    Args:
        name: Opcode identifying the register and immediate operand modes.
        registers: Register values to update in place.
        a: First operand, interpreted according to the opcode.
        b: Second operand, interpreted according to the opcode.
        c: Destination register index.

    Raises:
        ValueError: If the operation or a register index is invalid.
    """
    if name not in OPS or not 0 <= c < len(registers):
        raise ValueError("invalid device operation")
    try:
        registers[c] = OPS[name](registers, a, b)
    except IndexError as error:
        raise ValueError("register index out of bounds") from error
