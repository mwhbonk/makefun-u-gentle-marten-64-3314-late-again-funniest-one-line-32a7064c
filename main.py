#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single deadpan excuse for being late to work to
/output/entry.txt.

The line: the self-checkout accused its shopper of stealing a bag for
life, so the shopper had to wait for a human to believe them. It reads
exactly like something a person would say to a boss while stretching
the truth as far as it will go: a real, mundane, modern delay (the
self-checkout false alarm everyone has lived through), a straight face,
and the punch sitting at the very end -- "a human to believe me", the
machine accusing the human and a second human having to clear them.
The premise is one the rest of the field will not be using: no alarm,
no traffic, no dog, no cat, no lift, no smart fridge. One line, every
word earning its place.

Candidates ranked against the judge brief before this line was picked:
1. Self-checkout false alarm (chosen) -- a delay everyone has lived
   through, straight face, punch at the very end.
2. Neighbour's ladder ("he painted the whole house") -- strong
   escalation, but the politeness-trap premise is more common.
3. Revolving door behind a man with a trombone -- visual, but the
   excuse needs the boss to picture a scene rather than believe one.
4. Postman telling the shopper about his knee -- specific and funny,
   but the laugh is quieter and the line is shorter than the field's
   best.
"""
import os

LINE = "Sorry I'm late \u2014 the self-checkout accused me of stealing a bag for life, so I had to wait for a human to believe me."


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(LINE) <= 159, f"entry must be 1-159 chars, got {len(LINE)}"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what the gate will read must be exactly LINE.
    with open(out, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "round-trip mismatch: file content differs from LINE"
    print(f"wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()
