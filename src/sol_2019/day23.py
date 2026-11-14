"""2019 Day 23: Category Six."""

from src.sol_2019.intcode import Computer, parse_program
from src.solution import Solution


class Puzzle(Solution[list[int]]):
    def parse(self, text: str) -> list[int]:
        return parse_program(text)

    def network(self, data: list[int], *, repeated_nat: bool) -> int:
        """Run the packet network until the requested NAT condition occurs.

        Args:
            data: Initial Intcode program copied into each network computer.
            repeated_nat: Return the first NAT Y value delivered twice in a row;
                when false, return the first Y value addressed to the NAT.

        Returns:
            The Y value satisfying the selected condition.
        """
        computers = [Computer(data, [address]) for address in range(50)]
        fragments: list[list[int]] = [[] for _ in computers]
        nat: tuple[int, int] | None = None
        previous_y = None
        while True:
            idle = True
            for i, computer in enumerate(computers):
                if computer.halted:
                    raise ValueError("network computer unexpectedly halted")
                had_input = bool(computer.inputs)
                output = computer.run()
                if output is None and not computer.halted and not computer.inputs:
                    computer.inputs.append(-1)
                    output = computer.run()
                if had_input:
                    idle = False
                if output is not None:
                    idle = False
                    fragments[i].append(output)
                    if len(fragments[i]) == 3:
                        destination, x, y = fragments[i]
                        fragments[i].clear()
                        if destination == 255:
                            if not repeated_nat:
                                return y
                            nat = (x, y)
                        elif 0 <= destination < len(computers):
                            computers[destination].inputs.extend((x, y))
                        else:
                            raise ValueError("invalid network address")
            # A partial output packet is still in flight, even when every
            # computer's input queue is empty and no new output appeared.
            if (
                idle
                and all(not computer.inputs for computer in computers)
                and not any(fragments)
                and nat is not None
            ):
                x, y = nat
                if y == previous_y:
                    return y
                previous_y = y
                computers[0].inputs.extend((x, y))

    def part1(self, data: list[int]) -> int:
        return self.network(data, repeated_nat=False)

    def part2(self, data: list[int]) -> int:
        return self.network(data, repeated_nat=True)


solution = Puzzle(year=2019, day=23, title="Category Six")
