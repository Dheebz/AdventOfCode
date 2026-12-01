# Advent of Code

Advent of Code solutions and a small Python framework for creating, running and
testing puzzles. The main checkout contains solutions, examples and tests for
2015–2025, with typed solutions and no runtime dependencies.

## Get started

Install [mise](https://mise.jdx.dev/getting-started.html) and
[uv](https://docs.astral.sh/uv/getting-started/installation/).
Python 3.14 is selected by `.python-version`; uv can install it when missing.

```sh
mise run setup
mise run new 2015 1 "Not Quite Lisp"
```

For a new day, `new` creates these locally:

```text
src/sol_2015/day01.py        # Puzzle class and metadata
inputs/2015/day01.txt        # Personal input; ignored by Git
examples/2015/day01.txt      # Example from the puzzle
test/sol_2015/test_day01.py  # Example tests
```

1. Save your puzzle input in the input file.
2. Fill in `parse`, `part1`, and `part2` in the solution.
3. Paste a puzzle example in the example file.
4. Replace the expected test answers and remove skip markers as you finish each part.

```sh
mise run example 2015 1
mise run solution 2015 1
mise run solution 2015 1 -- --part 1
mise run solution 2015 1 -- --input "path/to/input.txt"
mise run tests test/sol_2015/test_day01.py -- -v
mise run check
```

The title is optional: `mise run new 2015 1` uses `Untitled puzzle`.
Quote titles containing spaces. Existing day files are never overwritten.
Unfinished parts print `not implemented`.

## Solution pattern

Each day extends `Solution` and exports an instance named `solution`:

```python
from collections.abc import Iterable

from src.solution import Solution

type Data = Iterable[int]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> Data:
        for line in text.splitlines():
            yield int(line)

    def part1(self, data: Data) -> int:
        return sum(data)

    def part2(self, data: Data) -> int:
        return max(data)


solution = Puzzle(year=2015, day=1, title="Puzzle title")
```

This illustrates the structure using numbers; it is not a solution to Day 1.
`Data` describes what the parser returns and the parts accept. The template uses
`Iterable[str]`; change the item type to suit the puzzle, such as `int` or a `Box`
dataclass. Other data structures, such as grids, are also supported.

`yield` produces items one at a time. The runner collects generator output before
solving so malformed input is reported even when a part would stop early. Each
part is parsed independently. In direct tests, call `parse(text)` separately for
each part; a generator can only be consumed once. Use `list(solution.parse(text))`
to inspect parsed items or exercise validation.

The base class supplies the constructor and the heading. Puzzle methods contain
the calculations and return an integer, string, or `None` when no answer exists.
The runner handles file reading and printing.

## Input and output

| Task | Input |
| --- | --- |
| `mise run solution YEAR DAY` | `inputs/YEAR/dayDD.txt` |
| `mise run example YEAR DAY` | `examples/YEAR/dayDD.txt` |
| `mise run solution YEAR DAY -- --input custom.txt` | `custom.txt` |

Mise tasks run from the repository root. Relative custom paths are relative to
that root. `--example` and `--input` cannot be combined.

After implementing Day 1, its `()())` example would print:

```text
2015 · Day 01 · Not Quite Lisp
Input: examples/2015/day01.txt
Part 1: -1
Part 2: 5
```

Text reaches `parse` unchanged. Choose `splitlines()`, `split()`, or `split("\n\n")`
to match the puzzle; only remove whitespace when the puzzle permits it.
Raise `ValueError` with a useful message for invalid input. The runner displays
short input errors; unexpected calculation errors retain their tracebacks.

Personal inputs stay local and are ignored by Git. Commit examples alongside the
solution and tests so checks can run without your personal input or AoC credentials.
Personal inputs are kept in this checkout's ignored `inputs/YEAR/dayDD.txt` files.

## Tests and checks

The generated tests are skipped placeholders. Replace `0` with the expected
answer and remove each `@pytest.mark.skip(...)` line as you implement that part.
Keep the names `test_part1` and `test_part2`; CI checks that both are collected.
For multiple examples, use parametrization:

```python
import pytest

from src.sol_2015.day01 import solution


@pytest.mark.parametrize(
    ("text", "floor"),
    [("(())", 0), ("(((", 3), ("())", -1)],
)
def test_part1(text: str, floor: int) -> None:
    assert solution.part1(solution.parse(text)) == floor
```

During development, local tests allow skipped unfinished parts. An empty scaffold
also passes with an explicit message that no solutions or tests exist yet.
CI requires example files and tests for both parts of each checked solution and
rejects skipped or expected-failure tests. A solution-only pull request checks
only its changed Python files and the affected days' tests, including days that
import a changed solution. A pull request touching the framework, configuration,
shared helpers, or any other file runs the full quality suite. Pushes to main
and manual runs also use the full suite.

## Progress reports

After a pull request is merged into `main`, the CI job runs the full checks once
and uses that same example-test run to update the marked progress section of the
project [README](README.md) and the report in each `src/sol_YEAR/README.md`.
Each year table links days to the puzzle pages and titles to the solutions, and
shows example-test status for each part and a total. The project overview links
to the year folders and sums those results across all years. The overview starts
at zero for 2015–2025; later years are added when their solution folder exists.
2015–2024 have 25 days and 50 possible stars. From 2025 onward, reports use 12
days and 24 possible stars.
The final day's part-two test checks the framework's `None` result.

These stars mean the example tests passed; they do not assert that an Advent of
Code account awarded stars.
Personal inputs, accepted answers, and session credentials are not read by the
report. The PR and post-merge jobs share a composite setup action; each event
uses one runner. To regenerate the reports locally from example tests:

```sh
uv run --locked pytest --junitxml=/tmp/aoc-example-tests.xml -o junit_duration_report=call
bash .github/actions/puzzles/report.sh report /tmp/aoc-example-tests.xml
```

The post-merge steps use the dedicated `dheebz-aoc-reports` GitHub App to commit
generated README changes to `main`. Install the app on the repository with
contents write access, configure `REPORT_APP_CLIENT_ID` as a repository variable
and `REPORT_APP_PRIVATE_KEY` as a repository secret, and allow the app to bypass
the pull request and required status-check rules. Configure separate rules to
block force pushes and deletion. The job stages only the project and year README
files and skips its own follow-up push. The app must be installed and these
settings configured again when creating a replacement repository.


## Commands

| Task | Purpose |
| --- | --- |
| `mise run setup` | Install development dependencies using `uv.lock` |
| `mise run new YEAR DAY ["Title"]` | Create a solution, input, example, and tests |
| `mise run solution YEAR DAY` | Run with personal input |
| `mise run example YEAR DAY` | Run with example input |
| `mise run tests` | Run all tests; append a path to select a day |
| `mise run test:framework` | Run framework tests |
| `mise run test:solution [YEAR [DAY]]` | Run solution tests, optionally for one year or day |
| `mise run lint` | Check code with Ruff |
| `mise run format` | Format Python files in place |
| `mise run format-check` | Check formatting without changing files |
| `mise run types` | Check types with ty |
| `mise run check [YEAR]` | Run tests, lint, formatting checks, and type checks, optionally for one year |

`mise tasks` lists the commands. Use `--` before forwarded options such as `-v`
or `--part`. Mise is a thin wrapper; equivalent uv commands work directly:

```sh
uv sync
uv run python -B main.py new 2015 1 "Not Quite Lisp"
uv run python -B main.py run 2015 1 --example
uv run pytest
uv run ruff check --no-cache .
uv run ruff format --no-cache --check .
uv run ty check
```

For runner help, use `uv run python -B main.py --help`.
Normal uv commands use the lockfile and update it if dependency settings change.
CI uses `--locked` to reject unexpected lockfile changes.

Mise disables Python bytecode and Ruff caches. Pytest's disk cache is disabled
in `pyproject.toml`. When running outside mise, use `python -B` and Ruff's
`--no-cache` as shown above to keep generated cache folders out of the project.

## Layout

```text
.github/workflows/ci.yml     # Required quality check
main.py                     # CLI entry point
mise.toml                   # Task shortcuts
pyproject.toml              # Version, dependencies, and tool settings
uv.lock                     # Resolved development dependencies
.github/actions/            # Reusable setup and puzzle-check actions
src/aoc.py                  # Day generation, input loading, and execution
src/solution.py             # Base class and puzzle metadata
src/template.py             # Solution template
templates/test_day.py.txt   # Test template
```
