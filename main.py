#!/usr/bin/env python3
"""One line on next week: Bitcoin and AI agents.

Entry for make.fun's "One Line on Next Week: Bitcoin and AI Agents"
bounty. The program writes a single prediction sentence to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader
sets that variable) and does nothing else. It is fully deterministic:
every run writes the same bytes.

The joke lands in three moves:
  1. A precise market call -- Bitcoin slips 3% at 3 a.m., a time
     when no human trader is awake to do anything about it.
  2. The agents take over -- ten million AI agents all spot the
     same dip and buy it in the same millisecond, so the market
     is no longer people trading, it is software trading with
     itself.
  3. The punchline -- by breakfast those same agents are
     panic-selling to each other, because a market made of agents
     panics exactly the way a market made of humans does, only
     faster and before anyone has had coffee.
"""

import os
import sys

PREDICTION = (
    "Next week Bitcoin dips 3% at 3 a.m., ten million AI agents buy "
    "the dip in the same millisecond, then panic-sell each other "
    "before breakfast."
)

LOWER_BOUND = 1
UPPER_BOUND = 160


def fail(message: str) -> int:
    print(f"bad entry: {message}", file=sys.stderr)
    return 1


def main() -> int:
    text = PREDICTION
    size = len(text)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        return fail(f"entry is {size} characters, must be {LOWER_BOUND}-{UPPER_BOUND}")
    if "\n" in text or "\r" in text:
        return fail("entry must fit on one line")
    if not text.endswith("."):
        return fail("entry must be one sentence, ending with a period")
    if text != text.strip():
        return fail("entry must not start or end with blank space")
    if not text.strip():
        return fail("entry must not be blank")

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    # The grader reads outputs as a different user (uid 65534), so the
    # file has to be world-readable no matter what umask is in effect.
    # The output folder itself is left alone: it may belong to another
    # user, and changing its mode would break the run.
    os.chmod(path, 0o644)
    # Read the file back and check the bytes on disk are exactly the
    # prediction: a quiet short write must fail out loud, not ship.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != text + "\n":
        return fail("entry.txt on disk is not the prediction")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
