#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (max 200 chars)."""
import os

ENTRY = (
    "60% chance: by end-2027 an AI agent will publicly buy compute from "
    "another agent with Lightning BTC, but under 1% of agent payments "
    "will use BTC; stablecoins win the plumbing."
)


MAX_CHARS = 200


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
