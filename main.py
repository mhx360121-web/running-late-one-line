#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today entry.

The cat is not an accident; the cat is a saboteur with eye contact,
and the lint roller is losing the negotiation.
"""

import os

ENTRY = (
    "My cat sat on my only clean shirt, stared me down, and shed "
    "with intent — I'm now losing a negotiation with a lint roller."
)

# The sealed gate accepts at most 200 characters on one line.
LIMIT = 200


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the excuse must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters")


if __name__ == "__main__":
    main()
