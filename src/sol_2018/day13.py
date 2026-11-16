"""2018 Day 13: Mine Cart Madness."""

from dataclasses import dataclass

from src.solution import Solution

type Coordinate = tuple[int, int]
DIRECTIONS: tuple[Coordinate, ...] = ((0, -1), (1, 0), (0, 1), (-1, 0))


@dataclass
class Cart:
    x: int
    y: int
    direction: int
    turns: int = 0
    alive: bool = True


type Data = tuple[dict[Coordinate, str], list[Cart]]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        tracks = {}
        carts = []
        for y, line in enumerate(text.splitlines()):
            for x, char in enumerate(line):
                if char in "^>v<":
                    carts.append(Cart(x, y, "^>v<".index(char)))
                    tracks[x, y] = "|" if char in "^v" else "-"
                elif char in "|-/\\+":
                    tracks[x, y] = char
                elif char != " ":
                    raise ValueError(f"invalid track character at {x},{y}")
        if not carts:
            raise ValueError("no carts")
        return tracks, carts

    def simulate(self, data: Data, *, first_collision: bool) -> Coordinate:
        tracks, original = data
        carts = [Cart(cart.x, cart.y, cart.direction, cart.turns) for cart in original]
        occupied = {(cart.x, cart.y): cart for cart in carts}
        seen = set()
        while True:
            state = tuple(
                sorted((c.x, c.y, c.direction, c.turns) for c in carts if c.alive)
            )
            if state in seen:
                raise ValueError("cart configuration repeats without a result")
            seen.add(state)
            if not first_collision and len(occupied) <= 1:
                if not occupied:
                    raise ValueError("all carts crashed")
                return next(iter(occupied))
            for cart in sorted(carts, key=lambda c: (c.y, c.x)):
                if not cart.alive:
                    continue
                del occupied[cart.x, cart.y]
                dx, dy = DIRECTIONS[cart.direction]
                cart.x += dx
                cart.y += dy
                position = (cart.x, cart.y)
                if position in occupied:
                    if first_collision:
                        return position
                    other = occupied.pop(position)
                    cart.alive = other.alive = False
                    continue
                if position not in tracks:
                    raise ValueError("cart left the track")
                track = tracks[position]
                if track == "+":
                    cart.direction = (cart.direction + (cart.turns % 3) - 1) % 4
                    cart.turns += 1
                elif track == "/":
                    cart.direction = (1, 0, 3, 2)[cart.direction]
                elif track == "\\":
                    cart.direction = (3, 2, 1, 0)[cart.direction]
                occupied[position] = cart

    def part1(self, data: Data) -> str:
        x, y = self.simulate(data, first_collision=True)
        return f"{x},{y}"

    def part2(self, data: Data) -> str:
        x, y = self.simulate(data, first_collision=False)
        return f"{x},{y}"


solution = Puzzle(year=2018, day=13, title="Mine Cart Madness")
