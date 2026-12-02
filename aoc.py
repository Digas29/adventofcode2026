"""Fetch Advent of Code puzzle text and input.

Usage: python aoc.py <day> [--year 2026]
Needs your session cookie in AOC_SESSION or a `.session` file (see README).
"""
import argparse
import html
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
UA = "github.com/adventofcode2026 fetch script (python urllib)"  # AoC asks scripts to identify themselves


def session() -> str:
    f = ROOT / ".session"
    token = os.environ.get("AOC_SESSION") or (f.read_text().strip() if f.exists() else "")
    if not token:
        sys.exit("No session cookie. Set AOC_SESSION or create .session (see README).")
    return token


def get(url: str) -> str:
    req = urllib.request.Request(url, headers={"Cookie": f"session={session()}", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req) as r:
            return r.read().decode()
    except urllib.error.HTTPError as e:
        sys.exit(f"{e.code} fetching {url} — puzzle not unlocked yet or session expired?")


def to_markdown(page: str) -> str:
    # ponytail: regex HTML->md, good enough for AoC's simple markup
    parts = re.findall(r'<article class="day-desc">(.*?)</article>', page, re.S)
    md = "\n\n".join(parts)
    md = re.sub(r"<h2.*?>(.*?)</h2>", r"## \1\n", md)
    md = re.sub(r"<pre><code>(.*?)</code></pre>", r"\n```\n\1```\n", md, flags=re.S)
    md = re.sub(r"</p>", "\n\n", md)
    md = re.sub(r"<li>", "- ", md)
    md = re.sub(r"<em.*?>(.*?)</em>", r"**\1**", md, flags=re.S)
    md = re.sub(r"<code>(.*?)</code>", r"`\1`", md, flags=re.S)
    md = re.sub(r"<a href=\"(.*?)\".*?>(.*?)</a>", r"[\2](\1)", md, flags=re.S)
    md = re.sub(r"<[^>]+>", "", md)
    return html.unescape(re.sub(r"\n{3,}", "\n\n", md)).strip() + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("day", type=int)
    p.add_argument("--year", type=int, default=2026)
    a = p.parse_args()

    base = f"https://adventofcode.com/{a.year}/day/{a.day}"
    out = ROOT / f"day{a.day:02d}"
    out.mkdir(exist_ok=True)

    puzzle = to_markdown(get(base))
    (out / "puzzle.md").write_text(puzzle)
    (out / "input.txt").write_text(get(base + "/input"))
    parts = puzzle.count("## ")
    print(f"Wrote {out.name}/puzzle.md ({parts} part{'s' * (parts != 1)}) and {out.name}/input.txt")


if __name__ == "__main__":
    main()
