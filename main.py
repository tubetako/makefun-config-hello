#!/usr/bin/env python3
"""Config Hello: one-line excuse for a 400-line config file.

The joke is built like the config it excuses: a tiny greeting buried
under production machinery it never asked for. The line names three
specific over-engineered pieces (load balancer, feature flags, schema)
so the excuse lands as a confession, not a generic shrug.
"""

import os
from pathlib import Path

ENTRY = (
    "I added 400 lines because 'hello world' deserved a load balancer, "
    "three feature flags, and a schema to apologise to in production."
)
MAX_CHARS = 300


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.count("400") == 1  # the config size is the joke's anchor
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
