#!/usr/bin/env python3
"""Write the one-line breakfast entry to entry.txt.

The line upgrades one plain egg with exactly one addition (feta) and
packs in the technique, quantity, pan heat, timing, a sizzle/set
checkpoint, and the finished plate, all under 180 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "Crumble 30g tangy feta in a dry pan over medium heat until it sizzles, "
    "crack 1 egg on top, cover 90 seconds until whites set, edges lace gold, "
    "yolk jammy, lift out crisp-side up."
)


def main() -> None:
    # Guard the sponsor's stricter cap (under 180 chars, one line) so a
    # future wording tweak can never silently break the gate.
    assert 1 <= len(ENTRY) < 180, f"entry must be under 180 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
