"""make.fun entry: The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to entry.txt.
The label must stay within the competition gate: 1-180 characters
and at most 25 words, a single line of plain text. One human, no refunds.
"""

import os
from pathlib import Path

ENTRY = (
    "WARNING: Contains one (1) human. Runs on caffeine and spite. "
    "Will not read instructions. May cry at commercials. No refunds."
)

LIMIT = 180
WORD_LIMIT = 25


def run() -> Path:
    """Validate the label against the gate, then write entry.txt."""
    chars = len(ENTRY)
    words = len(ENTRY.split())
    assert 1 <= chars <= LIMIT, f"entry is {chars} chars, limit is {LIMIT}"
    assert words <= WORD_LIMIT, (
        f"entry is {words} words, but the label allows at most {WORD_LIMIT}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = run()
    print(f"wrote {written}: {len(ENTRY)} chars, {len(ENTRY.split())} words")
