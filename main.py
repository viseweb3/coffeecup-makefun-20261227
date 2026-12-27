"""What an empty coffee cup would text you at 3 PM.

The mug texts like a neglected partner giving a status update:
still empty, still on the desk, now emotionally a pen pot. One
refill buys amnesia. Believably mug-voiced, tight, and inside the
160-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "3:04pm update: still empty, still on your desk, now emotionally "
    "a pen pot. one refill and i forget this ever happened."
)
LIMIT = 160


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.startswith("3:04pm") and ENTRY.endswith(".")
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
