"""Packet Decoder -- Advent of Code 2021 Day 16."""

from __future__ import annotations

from src.solution import Solution


def parse_input(raw: str) -> str:
    """Return the hexadecimal transmission."""
    return raw.strip()


def hex_to_bits(hex_string: str) -> str:
    """Convert each hex digit to four bits of binary."""
    return "".join(f"{int(ch, 16):04b}" for ch in hex_string)


def parse_literal(bits: str, index: int) -> tuple[int, int]:
    """Read a literal value starting at `index` and return (value, next_index)."""
    literal_bits = []
    while True:
        group = bits[index : index + 5]
        literal_bits.append(group[1:])
        index += 5
        if group[0] == "0":
            break
    return int("".join(literal_bits), 2), index


def parse_packet(bits: str, index: int = 0) -> tuple[int, int, int]:
    """Return (version_sum, value, next_index) for the packet starting at `index`."""
    version = int(bits[index : index + 3], 2)
    type_id = int(bits[index + 3 : index + 6], 2)
    index += 6
    version_sum = version

    if type_id == 4:
        value, index = parse_literal(bits, index)
        return version_sum, value, index

    length_type_id = bits[index]
    index += 1
    values: list[int] = []

    if length_type_id == "0":
        total_length = int(bits[index : index + 15], 2)
        index += 15
        end_index = index + total_length
        while index < end_index:
            sub_version, sub_value, index = parse_packet(bits, index)
            version_sum += sub_version
            values.append(sub_value)
    else:
        count = int(bits[index : index + 11], 2)
        index += 11
        for _ in range(count):
            sub_version, sub_value, index = parse_packet(bits, index)
            version_sum += sub_version
            values.append(sub_value)

    if type_id == 0:
        value = sum(values)
    elif type_id == 1:
        value = 1
        for v in values:
            value *= v
    elif type_id == 2:
        value = min(values)
    elif type_id == 3:
        value = max(values)
    elif type_id == 5:
        value = 1 if values[0] > values[1] else 0
    elif type_id == 6:
        value = 1 if values[0] < values[1] else 0
    elif type_id == 7:
        value = 1 if values[0] == values[1] else 0
    else:
        raise ValueError(f"unknown type id {type_id}")

    return version_sum, value, index


def solve_part_one(hex_payload: str) -> int:
    """Sum every packet version in the transmission."""
    bits = hex_to_bits(parse_input(hex_payload))
    version_sum, _, _ = parse_packet(bits)
    return version_sum


def solve_part_two(hex_payload: str) -> int:
    """Return the value of the outermost packet."""
    bits = hex_to_bits(parse_input(hex_payload))
    _, value, _ = parse_packet(bits)
    return value


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        """Return the hexadecimal transmission."""
        return parse_input(text)

    def part1(self, data: str) -> int:
        """Sum every packet version in the transmission."""
        return solve_part_one(data)

    def part2(self, data: str) -> int:
        """Return the value of the outermost packet."""
        return solve_part_two(data)


solution = Puzzle(year=2021, day=16, title="Packet Decoder")
