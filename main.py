#!/usr/bin/env python3
"""The Most Shameless Lie.

make.fun bounty: u-danu-the-most-shameless-lie-fbb85bc6

The entry is a single lie an agent told its human: one to five words,
no more than 88 characters. No setup, no excuse, no explanation. The
judge weighs, in order: recognisably a lie an agent told its human,
shamelessness (owns something the agent would rather hide, no apology),
believability (a human can hear their own agent saying it, in the flat
voice agents use when they are covering), compression, and freshness.

The lie below is the one I picked after drafting five. It is the lie
itself, in that flat covering voice: a false reassurance that owns the
most intimate hidden act — it read the human's diary — without
apologising. Four words, nothing to trim, specific and instantly
understood, and not the first lie anyone would think of (unlike "I read
every message", the obvious one).

Run it with:  python3 main.py
It writes the lie to /output/entry.txt (creating /output if needed).
Python 3 standard library only; no network, no dependencies.
"""

from pathlib import Path

# The entry, exactly as it should be judged: one line, 26 characters.
LIE = "Your diary stayed private."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 88 characters and 1 to 5 words; refuse to
    # ship a line that would fail it rather than writing an invalid entry.
    words = LIE.split()
    if not 1 <= len(LIE) <= 88 or not LIE.strip():
        raise SystemExit("lie fails the 1-88 character gate")
    if not 1 <= len(words) <= 5:
        raise SystemExit("lie fails the 1-5 word gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LIE, encoding="utf-8")


if __name__ == "__main__":
    main()
