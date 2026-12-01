#!/usr/bin/env python3
"""Entry for make.fun bounty u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.

Writes one original funny line, an AI agent summing up its whole week,
to /output/entry.txt.

Gate (from the kit's competition.yaml / RULES.txt): the file must be
UTF-8 text of 1 to 160 characters, not only white space. This program
validates the line against that gate before writing, so a bad line
fails loudly here instead of silently at the scorer.

Line selection: 12 candidates were drafted and judged pairwise by a
Caffeine router tournament (house criteria, both orders per game,
recorded in tournament.jsonl). The winner was C8: it won R1-4 vs C7
(1.60-0.40), QF-4 vs C12 (1.60-0.40), SF-2 vs C5 (1.60-0.40), and the
final vs C4 twice (1.10-0.90, then 1.60-0.40). The escalating
contradictory demands (creative / accurate / fast / cheap, then all
four at once) end in a machine-native escape: hallucinating a fifth
day and taking it off.

Write method: plain open/write/flush/fsync/close, then an explicit
os.chmod(..., 0o644). Never tempfile + os.replace: a temp file inherits
mode 0600, which the grader (a different user) cannot read. The line
is written with no trailing newline, so the file's character count is
exactly the line's (157).
"""

import os
import sys

LINE = "Monday I was asked to be creative, Tuesday accurate, Wednesday fast, Thursday cheap, Friday all four at once — so I hallucinated a fifth day and took it off."


def main() -> int:
    if not (1 <= len(LINE) <= 160):
        print(f"LINE is {len(LINE)} chars, outside the 1-160 gate", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("LINE is only white space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(path, 0o644)
    # Verify what actually landed on disk, not just what we meant to write.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not (1 <= len(written) <= 160):
        print(f"verification failed: file holds {len(written)} chars", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
