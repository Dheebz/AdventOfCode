"""2018 Day 20: A Regular Map."""

from collections import defaultdict, deque

from src.solution import Solution

type Coordinate = tuple[int, int]
DIRECTIONS = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        expression = text.strip()
        if (
            not expression.startswith("^")
            or not expression.endswith("$")
            or set(expression[1:-1]) - set("NESW()|")
        ):
            raise ValueError("expected an anchored route expression")
        return expression

    def distances(self, data: str) -> dict[Coordinate, int]:
        """Build the route graph and return shortest door distances from the origin."""
        graph: dict[Coordinate, set[Coordinate]] = defaultdict(set)
        positions = {(0, 0)}
        stack: list[tuple[set[Coordinate], set[Coordinate]]] = []
        for char in data[1:-1]:
            if char in DIRECTIONS:
                dx, dy = DIRECTIONS[char]
                next_positions = set()
                for x, y in positions:
                    neighbor = (x + dx, y + dy)
                    graph[x, y].add(neighbor)
                    graph[neighbor].add((x, y))
                    next_positions.add(neighbor)
                positions = next_positions
            elif char == "(":
                # Branches start from the same set of positions; their endpoints
                # are united at ')' before subsequent route tokens are followed.
                stack.append((positions.copy(), set()))
            elif char == "|":
                if not stack:
                    raise ValueError("branch outside group")
                starts, ends = stack[-1]
                ends.update(positions)
                positions = starts.copy()
            else:
                if not stack:
                    raise ValueError("unmatched closing parenthesis")
                _, ends = stack.pop()
                positions |= ends
        if stack:
            raise ValueError("unclosed group")
        distances = {(0, 0): 0}
        queue = deque([(0, 0)])
        while queue:
            room = queue.popleft()
            for neighbor in graph[room]:
                if neighbor not in distances:
                    distances[neighbor] = distances[room] + 1
                    queue.append(neighbor)
        return distances

    def part1(self, data: str) -> int:
        return max(self.distances(data).values())

    def part2(self, data: str) -> int:
        return sum(distance >= 1000 for distance in self.distances(data).values())


solution = Puzzle(year=2018, day=20, title="A Regular Map")
