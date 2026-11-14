"""2019 Day 8: Space Image Format."""

from src.solution import Solution

type Pattern = tuple[str, ...]
FONT: dict[Pattern, str] = {
    (".##.", "#..#", "#..#", "####", "#..#", "#..#"): "A",
    ("###.", "#..#", "###.", "#..#", "#..#", "###."): "B",
    (".##.", "#..#", "#...", "#...", "#..#", ".##."): "C",
    ("####", "#...", "###.", "#...", "#...", "####"): "E",
    ("####", "#...", "###.", "#...", "#...", "#..."): "F",
    (".##.", "#..#", "#...", "#.##", "#..#", ".###"): "G",
    ("#..#", "#..#", "####", "#..#", "#..#", "#..#"): "H",
    ("..##", "...#", "...#", "...#", "#..#", ".##."): "J",
    ("#..#", "#.#.", "##..", "#.#.", "#.#.", "#..#"): "K",
    ("#...", "#...", "#...", "#...", "#...", "####"): "L",
    (".##.", "#..#", "#..#", "#..#", "#..#", ".##."): "O",
    ("###.", "#..#", "#..#", "###.", "#...", "#..."): "P",
    ("###.", "#..#", "#..#", "###.", "#.#.", "#..#"): "R",
    (".###", "#...", "#...", ".##.", "...#", "###."): "S",
    ("#..#", "#..#", "#..#", "#..#", "#..#", ".##."): "U",
    ("####", "...#", "..#.", ".#..", "#...", "####"): "Z",
    ("#...", "#...", ".#.#", "..#.", "..#.", "..#."): "Y",
}


class Puzzle(Solution[str]):
    def parse(self, text: str) -> str:
        pixels = text.strip()
        if not pixels or set(pixels) - {"0", "1", "2"}:
            raise ValueError("expected image pixels 0, 1, or 2")
        return pixels

    def layers(self, data: str, width: int, height: int) -> list[str]:
        size = width * height
        if size < 1 or len(data) % size:
            raise ValueError("image data does not contain complete layers")
        return [data[i : i + size] for i in range(0, len(data), size)]

    def render(self, data: str, width: int, height: int) -> Pattern:
        layers = self.layers(data, width, height)
        pixels = []
        for i in range(width * height):
            pixel = next((layer[i] for layer in layers if layer[i] != "2"), "2")
            if pixel == "2":
                raise ValueError("pixel is transparent in every layer")
            pixels.append("#" if pixel == "1" else ".")
        return tuple(
            "".join(pixels[y * width : (y + 1) * width]) for y in range(height)
        )

    def part1(self, data: str) -> int:
        layer = min(self.layers(data, 25, 6), key=lambda row: row.count("0"))
        return layer.count("1") * layer.count("2")

    def part2(self, data: str) -> str:
        image = self.render(data, 25, 6)
        letters = []
        # Glyphs occupy four columns, with a fifth column between letters.
        for x in range(0, 25, 5):
            glyph = tuple(row[x : x + 4] for row in image)
            if glyph not in FONT:
                raise ValueError("unrecognized image glyph")
            letters.append(FONT[glyph])
        return "".join(letters)


solution = Puzzle(year=2019, day=8, title="Space Image Format")
