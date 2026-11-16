"""Advent of Code 2024 Day 09: Disk Fragmenter."""

from __future__ import annotations

from src.solution import Solution

Segment = tuple[int, int, int | None]

Data = str


def parse_input(raw: str) -> Data:
    """Return the trimmed disk fragment map.

    Args:
        raw: Raw puzzle input consisting of digits.

    Returns:
        Stripped string representing the map.
    """
    return raw.strip()


def expand_blocks(map_str: str) -> list[int]:
    """Expand the disk map string into a block-by-block list.

    Args:
        map_str: Stripped fragment string representing alternating file/free lengths.

    Returns:
        List where each index maps to either a file ID or -1 for free space.
    """
    blocks: list[int] = []
    for idx, ch in enumerate(map_str.strip()):
        length = int(ch)
        if length == 0:
            continue
        if idx % 2 == 0:
            blocks.extend([idx // 2] * length)
        else:
            blocks.extend([-1] * length)
    return blocks


def checksum_blocks(blocks: list[int]) -> int:
    """Aggregate block positions into a checksum.

    Args:
        blocks: Expanded block list with file and free identifiers.

    Returns:
        Integer checksum computed as sum(pos * file_id) for occupied blocks.
    """
    total = 0
    for pos, file_id in enumerate(blocks):
        if file_id != -1:
            total += pos * file_id
    return total


def solve_part_one(data: Data) -> int:
    """Compute the checksum after compacting the fragment map.

    Args:
        data: Disk map string returned from `parse_input`.

    Returns:
        Checksum value after pairing free slots with files.
    """
    map_str = data
    blocks = expand_blocks(map_str)
    left = 0
    right = len(blocks) - 1

    while left < right:
        while left < len(blocks) and blocks[left] != -1:
            left += 1
        while right >= 0 and blocks[right] == -1:
            right -= 1
        if left >= right:
            break
        blocks[left], blocks[right] = blocks[right], -1
        left += 1
        right -= 1

    return checksum_blocks(blocks)


def build_segments(map_str: str) -> list[Segment]:
    """Convert the map string into explicit segments.

    Args:
        map_str: Disk map string from `parse_input`.

    Returns:
        List of (start, length, file_id) entries describing the disk layout.
    """
    segments: list[Segment] = []
    pos = 0
    for idx, ch in enumerate(map_str.strip()):
        length = int(ch)
        if length == 0:
            continue
        if idx % 2 == 0:
            segments.append((pos, length, idx // 2))
        else:
            segments.append((pos, length, None))
        pos += length
    return segments


def merge_free(segments: list[Segment]) -> list[Segment]:
    """Merge consecutive free segments to maintain compact representation.

    Args:
        segments: Sorted list of disk segments.

    Returns:
        List with adjacent free segments merged.
    """
    merged: list[Segment] = []
    for seg in sorted(segments, key=lambda s: s[0]):
        if (
            merged
            and seg[2] is None
            and merged[-1][2] is None
            and merged[-1][0] + merged[-1][1] == seg[0]
        ):
            last = merged[-1]
            merged[-1] = (last[0], last[1] + seg[1], last[2])
        else:
            merged.append(seg)
    return merged


def checksum_segments(segments: list[Segment]) -> int:
    """Compute checksum information from segment metadata.

    Args:
        segments: List of disk segments.

    Returns:
        Checksum calculated using segment positions and lengths.
    """
    total = 0
    for start, length, file_id in segments:
        if file_id is None:
            continue
        total_len = length
        total += file_id * (total_len * start + total_len * (total_len - 1) // 2)
    return total


def solve_part_two(data: Data) -> int:
    """Rebuild invalid segments greedily and compute checksum.

    Args:
        data: Disk map string from `parse_input`.

    Returns:
        Checksum after rebalancing the layout.
    """
    map_str = data
    # Zero-length files still consume IDs and can leave adjacent free spans.
    segments = merge_free(build_segments(map_str))
    file_ids = sorted((seg[2] for seg in segments if seg[2] is not None), reverse=True)

    for target in file_ids:
        seg_idx = next(i for i, seg in enumerate(segments) if seg[2] == target)
        file_start, file_len, _ = segments[seg_idx]

        best_idx: int | None = None
        for i, seg in enumerate(segments[:seg_idx]):
            if seg[2] is None and seg[1] >= file_len:
                best_idx = i
                break
        if best_idx is None:
            continue

        free_seg = segments[best_idx]
        new_file = (free_seg[0], file_len, target)

        if free_seg[1] == file_len:
            segments.pop(best_idx)
            if best_idx < seg_idx:
                seg_idx -= 1
        else:
            segments[best_idx] = (free_seg[0] + file_len, free_seg[1] - file_len, None)

        segments[seg_idx] = (file_start, file_len, None)

        insert_pos = 0
        while insert_pos < len(segments) and segments[insert_pos][0] < new_file[0]:
            insert_pos += 1
        segments.insert(insert_pos, new_file)

        segments = merge_free(segments)

    return checksum_segments(segments)


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        return parse_input(text)

    def part1(self, data: Data) -> int:
        return solve_part_one(data)

    def part2(self, data: Data) -> int:
        return solve_part_two(data)


solution = Puzzle(year=2024, day=9, title="Disk Fragmenter")
