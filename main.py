#!/usr/bin/env python3
"""One-liner entry: One Instant Noodle Pack, One Genius Upgrade.

Writes the entry line to /output/entry.txt (UTF-8, mode 0644).
"""

import os

def entry_text():
    """Return the one-line entry text."""
    return "Crack an egg into the just-drained noodles with the seasoning oil and a knob of butter, then toss until the heat turns it into a silky golden sauce that coats every strand."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = entry_text()
    assert len(text) == 172, f"unexpected entry length: {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
