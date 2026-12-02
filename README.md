# adventofcode2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026) in Python. 12 days, 2 parts each.

## Layout

```
aoc.py              # fetches puzzle text + input for a day
dayNN/solution.py   # part1() / part2()
dayNN/puzzle.md     # problem text (fetched, gitignored)
dayNN/input.txt     # your puzzle input (fetched, gitignored)
```

## Setup

```sh
uv init --bare        # or your own uv env
```

Inputs and part 2 are tied to your account, so the fetch script needs your session cookie:

1. Log in at https://adventofcode.com with **[GitHub]**.
2. DevTools → Application/Storage → Cookies → `adventofcode.com` → copy the `session` value.
3. Save it: `echo "<cookie>" > .session` (gitignored) or `export AOC_SESSION=<cookie>`.

The cookie lasts about a month; refetch it when you get 400/500 errors.

## Daily flow

```sh
uv run aoc.py 1               # writes day01/puzzle.md + day01/input.txt
uv run day01/solution.py      # solve part 1, submit on the site
uv run aoc.py 1               # fetch again: puzzle.md now has part 2
uv run day01/solution.py example.txt   # run against a pasted example
```

Puzzles unlock at midnight EST (05:00 UTC). Please don't hammer the server; fetch once per part.
