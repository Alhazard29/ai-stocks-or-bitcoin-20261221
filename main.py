#!/usr/bin/env python3
"""Emit the single prediction line required by this bounty.

The program is intentionally tiny: it creates the output directory when
needed, writes exactly one UTF-8 line, and normalises the file mode so the
grader can read the result regardless of the invoking umask.
"""

from pathlib import Path

PREDICTION = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "your boss will pay for AI to do your job before your landlord "
    "accepts Bitcoin for rent."
)
ENTRY_FILE = Path("/output/entry.txt")


def write_entry(destination: Path = ENTRY_FILE) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PREDICTION + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    write_entry()
