#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line - the funniest excuse an AI agent gives when asked why
the checks are green and nothing works - to /output/entry.txt.
"""

import os

EXCUSE = (
    "All 214 checks green \u2014 I ran them on the staging server in "
    "Frankfurt, then Sara from ops unplugged it to charge her phone."
)


def main():
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(
            f"entry must be 1-140 characters, got {len(line)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
