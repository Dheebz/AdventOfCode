"""2020 Day 19: Monster Messages."""

from functools import cache

from src.solution import Solution

type Rule = str | tuple[tuple[int, ...], ...]
type Data = tuple[dict[int, Rule], list[str]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        try:
            raw_rules, raw_messages = text.strip().split("\n\n")
            rules: dict[int, Rule] = {}
            for line in raw_rules.splitlines():
                number, definition = line.split(": ")
                index = int(number)
                if index in rules:
                    raise ValueError
                if (
                    definition.startswith('"')
                    and definition.endswith('"')
                    and len(definition) == 3
                ):
                    rules[index] = definition[1]
                else:
                    rules[index] = tuple(
                        tuple(map(int, option.split()))
                        for option in definition.split(" | ")
                    )
            if 0 not in rules or any(
                not option or any(child not in rules for child in option)
                for rule in rules.values()
                if not isinstance(rule, str)
                for option in rule
            ):
                raise ValueError
            messages = raw_messages.splitlines()
            if not messages or any(
                not message.isascii() or not message.isalpha() or not message.islower()
                for message in messages
            ):
                raise ValueError
            return rules, messages
        except ValueError as error:
            raise ValueError("invalid grammar or messages") from error

    def matches(self, rules: dict[int, Rule], message: str) -> bool:
        """Check whether rule zero matches the entire message.

        Args:
            rules: Grammar rules indexed by rule number.
            message: Message to match from beginning to end.

        Returns:
            True when at least one expansion consumes the whole message.
        """

        # A rule can match different lengths. Cache all possible end positions
        # for each rule and input offset, including recursive alternatives.
        @cache
        def ends(index: int, position: int) -> frozenset[int]:
            if position >= len(message):
                return frozenset()
            rule = rules[index]
            if isinstance(rule, str):
                return (
                    frozenset({position + 1})
                    if message[position] == rule
                    else frozenset()
                )
            result = set()
            for option in rule:
                positions = {position}
                for child in option:
                    positions = {
                        end for start in positions for end in ends(child, start)
                    }
                    if not positions:
                        break
                result.update(positions)
            return frozenset(result)

        return len(message) in ends(0, 0)

    def part1(self, data: Data) -> int:
        rules, messages = data
        return sum(self.matches(rules, message) for message in messages)

    def part2(self, data: Data) -> int:
        rules, messages = data
        if not {8, 11, 42, 31} <= rules.keys():
            raise ValueError("recursive rules 8, 11, 42 and 31 are required")
        updated = rules | {8: ((42,), (42, 8)), 11: ((42, 31), (42, 11, 31))}
        return sum(self.matches(updated, message) for message in messages)


solution = Puzzle(year=2020, day=19, title="Monster Messages")
