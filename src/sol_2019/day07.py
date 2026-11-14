"""2019 Day 7: Amplification Circuit."""

from itertools import permutations

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def signal(
        self, data: list[int], phases: tuple[int, ...], *, feedback: bool
    ) -> int:
        """Run amplifiers until the final machine halts and return its output.

        Args:
            data: Intcode program copied into each amplifier.
            phases: One initial phase input for each amplifier.
            feedback: Route the final amplifier's output back to the first.

        Returns:
            The last output produced by the final amplifier.

        Raises:
            ValueError: If machines deadlock or produce no final output.
        """
        computers = [Computer(data, [phase]) for phase in phases]
        computers[0].inputs.append(0)
        last = None
        while not computers[-1].halted:
            # A machine can consume input without output; advancing its PC is
            # progress and must not be mistaken for a deadlock.
            progress = False
            for i, computer in enumerate(computers):
                if computer.halted:
                    continue
                before = computer.pc
                output = computer.run()
                progress |= (
                    output is not None or computer.pc != before or computer.halted
                )
                if output is not None:
                    if i == len(computers) - 1:
                        last = output
                    if i + 1 < len(computers):
                        computers[i + 1].inputs.append(output)
                    elif feedback:
                        computers[0].inputs.append(output)
            if not progress:
                raise ValueError("amplifiers deadlocked")
        if last is None:
            raise ValueError("amplifiers produced no output")
        return last

    def part1(self, data: list[int]) -> int:
        return max(
            self.signal(data, phases, feedback=False)
            for phases in permutations(range(5))
        )

    def part2(self, data: list[int]) -> int:
        return max(
            self.signal(data, phases, feedback=True)
            for phases in permutations(range(5, 10))
        )


solution = Puzzle(year=2019, day=7, title="Amplification Circuit")
