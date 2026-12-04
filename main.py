#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

The contest asks for the sharpest one-line patch note for Planet
Earth v2.0, in the voice of a software changelog. The entry is at
most 180 characters on one line; the assert below enforces that
before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 156 characters — Planet Earth v2.0: sleep ships, the moon is removed.
ENTRY = "v2.0: Fixed — humans now spawn with a working off switch (sleep). Known issue: the weather still ignores user feedback. Removed: one (1) moon. It was spare."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
