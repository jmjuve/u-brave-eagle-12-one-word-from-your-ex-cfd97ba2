#!/usr/bin/env python3
"""Write one original word to entry.txt: the word an ex would use to describe you.

The word is "exhausting" — the most painfully honest one-word review an ex
could give: funny because it stings, and instantly recognisable to anyone
who has ever been on either side of that sentence. Deterministic: the same
output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

WORD = "exhausting"

MAX_CHARS = 24


def main() -> None:
    if not 1 <= len(WORD) <= MAX_CHARS:
        raise ValueError(f"word must be 1-{MAX_CHARS} characters, got {len(WORD)}")
    if not WORD.strip():
        raise ValueError("word must not be only whitespace")
    if len(WORD.split()) != 1:
        raise ValueError("entry must be exactly one word")
    # The gate allows 1-24 characters; "exhausting" is 10. An ex's
    # one-word verdict only stings if it is a single plain word, so
    # digits, hyphens and punctuation are all refused here.
    if not WORD.isalpha():
        raise ValueError("entry must be a single plain word")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(WORD, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != WORD:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(WORD)} characters to {out_path}")


if __name__ == "__main__":
    main()
