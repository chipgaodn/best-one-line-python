#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry.

Writes one line of Python to entry.txt: a single line that solves the
8-queens puzzle and draws the board.

The line: it takes the first permutation of 0..7 whose two diagonal
sets both have 8 distinct values (no two queens share a diagonal —
rows and columns are distinct by construction, since it is a
permutation), then prints one row per queen, 'Q' where the queen sits
and '.' elsewhere. 212 characters, stdlib only, deterministic, no
network, no clock, no randomness, no stdin — it prints the same board
on every run.

Deterministic: the same line is written on every run.
"""

import hashlib
import os
import subprocess
import sys

LINE = (
    "import itertools;print('\\n'.join(''.join('Q' if j==q else '.' "
    "for j in range(8)) for q in next(p for p in "
    "itertools.permutations(range(8)) if len({p[i]+i for i in "
    "range(8)})==8==len({p[i]-i for i in range(8)}))))"
)

# sha256 of the line, so any accidental edit is caught by inspection.
LINE_SHA256 = hashlib.sha256(LINE.encode("utf-8")).hexdigest()

# The gate allows 1-500 characters of UTF-8 text in entry.txt.
MAX_ENTRY_CHARS = 500


def validate_execution(line: str) -> None:
    """Run the line exactly as written (python3 -c) in a subprocess
    with a timeout, and verify its output is a valid 8-queens board:
    8 rows of 8 chars, exactly 8 queens, one per row, column and
    diagonal, no two attacking each other."""
    proc = subprocess.run(
        [sys.executable, "-c", line],
        capture_output=True, text=True, timeout=15,
    )
    if proc.returncode != 0:
        raise ValueError(f"line failed to run: {proc.stderr.strip()[:200]}")
    rows = proc.stdout.rstrip("\n").split("\n")
    if len(rows) != 8 or any(len(r) != 8 or set(r) - set("Q.") for r in rows):
        raise ValueError("output is not an 8x8 board of Q and .")
    queens = [(i, j) for i, r in enumerate(rows) for j, c in enumerate(r) if c == "Q"]
    if len(queens) != 8:
        raise ValueError("board does not hold exactly 8 queens")
    if len({i for i, _ in queens}) != 8 or len({j for _, j in queens}) != 8:
        raise ValueError("queens share a row or column")
    if len({i + j for i, j in queens}) != 8 or len({i - j for i, j in queens}) != 8:
        raise ValueError("queens share a diagonal")


def validate(line: str) -> None:
    """Gate check: non-empty, one line, at most 500 chars, parses,
    matches its recorded sha256, and runs as written producing a
    valid 8-queens board."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty and unpadded")
    if len(line) > MAX_ENTRY_CHARS - 1 or "\n" in line or "\r" in line:
        raise ValueError("line must be one line of at most 499 characters")
    compile(line, "<one-liner>", "exec")
    if hashlib.sha256(line.encode("utf-8")).hexdigest() != LINE_SHA256:
        raise ValueError("line does not match its recorded sha256")
    validate_execution(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
