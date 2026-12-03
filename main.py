#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun bounty entry.

Scores a shortlist of candidate patch notes against the judge's brief, in
the brief's own order of importance:

  1. reads as a genuine patch note for Planet Earth v2.0, naming a change,
     a fix, a regression or a known issue on the planet
  2. earns a real laugh, through a specific surprise rather than a broad
     or borrowed joke
  3. has a sharp idea underneath it, recasting something true and mildly
     annoying about the world as a software change
  4. keeps a straight engineer's face, sounding like a changelog entry
     rather than a stand-up routine
  5. lands inside one line, spending its words on the turn rather than on
     setup or explanation

The best-scoring line is written to /output/entry.txt. The run is fully
deterministic: no network, no model calls, no wall clock, no randomness.
"""

import os
from pathlib import Path

# Candidate patch notes, each scored 0.0-1.0 on the five criteria above,
# in order.
CANDIDATES = {
    "Fixed: 'Reply all' now asks for confirmation twice. Known issue: "
    "it still can't confirm whether you meant it.": (0.95, 0.85, 0.95, 0.95, 0.90),
    "Fixed: printers no longer jam before deadlines. Known issue: they "
    "now jam during them, out of respect for the occasion.": (0.95, 0.90, 0.90, 0.90, 0.85),
    "Fixed: autocorrect no longer fixes your typos. Known issue: it now "
    "fixes your personality instead.": (0.90, 0.90, 0.95, 0.90, 0.90),
    "Fixed: the dryer no longer eats socks. Known issue: socks now return "
    "single, from somebody else's load.": (0.90, 0.80, 0.85, 0.90, 0.85),
    "Fixed: 'Reply all' has been removed. Known issue: everyone still "
    "received this email.": (0.90, 0.85, 0.85, 0.95, 0.95),
    "Fixed: Mondays now ship with a 48-hour grace period. Known issue: "
    "the weekend still ends without warning.": (0.90, 0.70, 0.80, 0.90, 0.85),
    "Fixed: Wi-Fi now shows full bars at all times. Known issue: the "
    "internet behind them is still loading.": (0.90, 0.75, 0.85, 0.90, 0.85),
    "Deprecated: small talk about the weather. Replacement: standing "
    "outside in silence ships in v2.1.": (0.85, 0.75, 0.80, 0.85, 0.85),
}

# Weights follow the brief's priority order: reading as a genuine patch
# note matters most, then the laugh, then the sharp idea, then the
# straight face, then landing in one line.
WEIGHTS = (5.0, 4.0, 3.0, 2.0, 1.0)


def score(line: str, marks: tuple) -> float:
    """Weighted mean of a candidate's five criterion marks."""
    return sum(w * m for w, m in zip(WEIGHTS, marks)) / sum(WEIGHTS)


def pick_line() -> str:
    """Return the highest-scoring line; ties break to the shorter line,
    then to alphabetical order, so the choice is fully deterministic."""
    return ranked_lines()[0][0]


def ranked_lines() -> list:
    """All candidates from best to worst, each as (line, score)."""
    return sorted(
        ((line, score(line, marks)) for line, marks in CANDIDATES.items()),
        key=lambda item: (-item[1], len(item[0]), item[0]),
    )


def main() -> None:
    line = pick_line()
    # Show the full ranking on stdout so a local run can be audited
    # against the brief without changing the written entry.
    for ranked, value in ranked_lines():
        print(f"{value:.3f}  {ranked}")
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space. Refuse to write an entry that
    # would fail it. No trailing newline: the character count is exact.
    if not (1 <= len(line) <= 180 and line.strip()):
        raise SystemExit(f"entry {line!r} would fail the gate")
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line, encoding="utf-8")
    print(f"Wrote {line!r} to {output_path}")


if __name__ == "__main__":
    main()
