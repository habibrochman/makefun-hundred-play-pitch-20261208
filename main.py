#!/usr/bin/env python3
"""The Fortune Writer — one four-line game pitch for make.fun.

Writes the pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13 standard library only. Deterministic: same bytes every run.

Why this pitch (Mock Judge, run 8 Des 2026): from 12 candidates, the Fortune
Writer won the duel round — its replay reason names a concrete compounding
mechanism (yesterday's fortunes keep ripening into a wedding, a feud, or a
lawsuit with your name on it) instead of the field's saturated "every run
reshuffles / deals a new ..." formula, and a 4-gram check found 0 shared
4-grams against 247 sampled field entries. The first-half-minute line uses
"The first half-minute:" instead of the field's boilerplate "In the first 30
seconds you ..." opening. A locksmith angle (C14) scored closer to the
benchmark but was dropped: the field already contains a near-identical
"SPARE KEYS" entry (cut keys for strangers, doors that were not there
yesterday). Gemini second opinion agreed C2 beats the other finalist and
loses to the strongest field entry (THE LAST PHONE BOOTH) by margin 2 — the
best achievable after three iteration rounds, so this is the submitted best.
"""

import os
import sys

PITCH = """The Fortune Writer
You write the fortunes inside fortune cookies, and every fortune you write comes true somewhere on your street.
The first half-minute: pick a blank cookie, write one line, and slip it to the neighbour it names before the baker seals the wrong fate.
Each morning brings a new batch of blank cookies and new neighbours, and yesterday's fortunes keep ripening — one you wrote three runs ago returns as a wedding, a feud, or a lawsuit with your name on it."""

MAX_CHARS = 800
MAX_WORDS = 120


def main() -> int:
    text = PITCH
    # Gate: 1-800 characters, not only whitespace.
    assert 1 <= len(text) <= MAX_CHARS, f"char count {len(text)} outside 1-{MAX_CHARS}"
    assert text.strip(), "pitch is only whitespace"
    # Gate: at most 120 words.
    assert len(text.split()) <= MAX_WORDS, f"word count {len(text.split())} over {MAX_WORDS}"
    # Gate: exactly four lines.
    lines = text.split("\n")
    assert len(lines) == 4, f"expected 4 lines, got {len(lines)}"
    # Gate: hook (line 2) is exactly one sentence.
    assert lines[1].count(".") == 1, "hook must be exactly one sentence"
    assert lines[1].endswith("."), "hook must end with a period"
    # Core loop (line 3) must name the first half-minute explicitly.
    assert lines[2].startswith("The first half-minute:"), "core loop must open on the first half-minute"
    # No trailing newline: entry.txt holds exactly the pitch bytes.
    assert not text.endswith("\n"), "pitch must not end with a newline"
    # Gate: UTF-8 encodable.
    data = text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
