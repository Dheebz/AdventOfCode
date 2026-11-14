"""2015 Day 23: Opening the Turing Lock."""

from src.solution import Solution

type Data = list[tuple[str, ...]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        program = []
        for number, line in enumerate(text.splitlines(), 1):
            parts = tuple(line.replace(",", "").split())
            try:
                op = parts[0]
                if (
                    op in {"hlf", "tpl", "inc"}
                    and len(parts) == 2
                    and parts[1] in {"a", "b"}
                ):
                    pass
                elif op == "jmp" and len(parts) == 2:
                    int(parts[1])
                elif (
                    op in {"jie", "jio"} and len(parts) == 3 and parts[1] in {"a", "b"}
                ):
                    int(parts[2])
                else:
                    raise ValueError
            except (ValueError, IndexError) as error:
                raise ValueError(f"line {number}: invalid instruction") from error
            program.append(parts)
        return program

    def run(self, data: Data, a: int = 0) -> dict[str, int]:
        registers = {"a": a, "b": 0}
        pc = 0
        while 0 <= pc < len(data):
            op, *args = data[pc]
            jump = 1
            if op == "hlf":
                registers[args[0]] //= 2
            elif op == "tpl":
                registers[args[0]] *= 3
            elif op == "inc":
                registers[args[0]] += 1
            elif op == "jmp":
                jump = int(args[0])
            elif op == "jie" and registers[args[0]] % 2 == 0:
                jump = int(args[1])
            elif op == "jio" and registers[args[0]] == 1:
                jump = int(args[1])
            pc += jump
        return registers

    def part1(self, data: Data) -> int:
        return self.run(data)["b"]

    def part2(self, data: Data) -> int:
        return self.run(data, 1)["b"]


solution = Puzzle(year=2015, day=23, title="Opening the Turing Lock")
