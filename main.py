#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes the winning one-sentence pitch for QueueCoin to entry.txt.
Stdlib only, no network, no subprocess, deterministic.
"""

import os

ENTRY = (
    "QueueCoin ($QUEUE): the only memecoin you can buy while waiting "
    "in line, because the line is the entire use case."
)


def main():
    # Bounty gate: the entry must be one line of 1-160 characters.
    # Refuse to emit an invalid entry rather than writing it anyway.
    assert 1 <= len(ENTRY) <= 160, (
        f"entry must be 1-160 characters, got {len(ENTRY)}"
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
