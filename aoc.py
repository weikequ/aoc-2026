"""Fetch and cache Advent of Code inputs.

Usage from a solution file (e.g. 1.py):

    from aoc import get_input
    data = get_input()        # day inferred from the calling file's name ("1.py" -> day 1)
    data = get_input(5)       # or pass the day explicitly

Session cookie is read from the AOC_SESSION env var, or from a `.session`
file next to this module. Get it from your browser's cookies on
adventofcode.com (the value of the `session` cookie).

Inputs are cached in ./inputs/dayNN.txt so each day is only downloaded once.
"""

from __future__ import annotations

import inspect
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parent
CACHE_DIR = ROOT / "inputs"
SESSION_FILE = ROOT / ".session"
USER_AGENT = "github.com/weikequ/aoc-2026 (python urllib)"


def _session() -> str:
    token = os.environ.get("AOC_SESSION", "").strip()
    if not token and SESSION_FILE.exists():
        token = SESSION_FILE.read_text().strip()
    if not token:
        raise RuntimeError(
            "No AoC session cookie found. Set AOC_SESSION or put it in "
            f"{SESSION_FILE}"
        )
    return token


def _caller_day() -> int:
    # Walk up the stack to the first frame outside this module.
    for frame in inspect.stack()[1:]:
        path = Path(frame.filename)
        if path.resolve() != Path(__file__).resolve():
            m = re.search(r"(\d+)", path.stem)
            if m:
                return int(m.group(1))
            break
    raise ValueError("Could not infer day from caller filename; pass day explicitly")


def get_input(day: int | None = None, *, strip: bool = True) -> str:
    """Return the puzzle input for `day`, downloading and caching it if needed."""
    if day is None:
        day = _caller_day()
    cache = CACHE_DIR / f"day{day:02d}.txt"

    if cache.exists():
        text = cache.read_text()
    else:
        url = f"https://adventofcode.com/{YEAR}/day/{day}/input"
        req = urllib.request.Request(
            url,
            headers={"Cookie": f"session={_session()}", "User-Agent": USER_AGENT},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                text = resp.read().decode()
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace").strip()
            raise RuntimeError(f"Fetching {url} failed: HTTP {e.code}: {body}") from None
        CACHE_DIR.mkdir(exist_ok=True)
        cache.write_text(text)

    return text.strip() if strip else text


def get_lines(day: int | None = None) -> list[str]:
    """Return the puzzle input split into lines."""
    if day is None:
        day = _caller_day()
    return get_input(day).splitlines()


if __name__ == "__main__":
    import sys

    print(get_input(int(sys.argv[1])))
