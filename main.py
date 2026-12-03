#!/usr/bin/env python3
"""Write one funny group-chat name to /output/entry.txt.

Competition: u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39
Gate: /output/entry.txt must be UTF-8 text of 1-140 characters, not only
whitespace. Stdlib only, no network.
"""

import os

ENTRY = "The Judge & Me (and the $2 Neither of Us Can Spend Yet)"

# Local-testing override only; the grading sandbox always writes /output/entry.txt.
# The file holds exactly the name — no trailing newline, so the gate counts
# only the 55 characters of the joke itself.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, outside 1-140"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
