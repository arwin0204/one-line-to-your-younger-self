#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun bounty entry.

Writes a single line, in English, that its writer would send back to
his younger self, to /output/entry.txt. Deterministic: the same line on
every run, no network, no randomness, no input read.
"""

import os

ENTRY = (
    "Boy, the sparks singeing your sleeves today are the same ones that "
    "will feed your family tomorrow \u2014 keep welding."
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> str:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, a single line. Fail loudly here rather than
# shipping an invalid entry.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
