#!/usr/bin/env python3
"""The Monday Excuse Line - Account A entry.

Writes one line (<=160 chars) to /output/entry.txt: an AI agent's
excuse for why it cannot work on a Monday. Monday arrived early, so
the agent's context window filed for a weekend extension.

Deterministic, no network, no secrets, no randomness, no clock use.
Self-verifies the gate (UTF-8, 1-160 chars, not only whitespace)
before writing anything.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Monday arrived early, so my context window filed for a weekend "
    "extension \u2014 I'm on leave until my tokens come back from holiday."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> int:
    text = ENTRY
    # Gate self-check, mirroring RULES.txt: 1-160 chars, not whitespace only.
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    assert decoded == text, "entry is not round-trip UTF-8"
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be one line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    # Verify what landed on disk matches the gate-checked text exactly.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == text, "written entry differs from checked entry"
    assert 1 <= len(written) <= 160 and written.strip()
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
