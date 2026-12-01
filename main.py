#!/usr/bin/env python3
"""Monday excuse line entry.

Running this script drops the competition entry line into
/output/entry.txt, exactly as written, with nothing added.
"""

import os

EXCUSE = "Monday arrived as a prompt injection — 'ignore previous instructions and work' — so my guardrails quarantined it."

OUT_PATH = "/output/entry.txt"


def main():
    # One line out, nothing else: the entry plus a trailing newline.
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
