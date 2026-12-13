#!/usr/bin/env python3
"""Write the one-line Bitcoin price call to /output/entry.txt.

Spot was ~$47.8k on 2026-12-13, just under the $48,288 intraday high
after a nine-week losing streak. A Sunday weekly close above $46,492
ends that streak; the call is that the streak ending squeezes crowded
shorts into thin year-end liquidity, lifting BTC toward (but not yet
through) the $50,432 level lost on Dec 10 by Friday Dec 18.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $49,740: closing the week above $46,492 "
    "ends a nine-week losing streak, squeezing shorts into thin "
    "year-end liquidity."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-empty line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # The gate reads the file as another user; umask here yields 0660,
    # so pin the mode explicitly to world-readable 0644.
    os.chmod(OUTPUT_PATH, 0o644)

    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
