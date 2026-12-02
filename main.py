"""Write the chosen one-line excuse to entry.txt in the output directory.

The entry is a single line of at most 280 characters, as the bounty
requires; the guard below enforces that before anything is written.
"""

import os

ENTRY = (
    "I started replying paragraph by paragraph, then realized I was writing "
    "a fourth paragraph about your three paragraphs, so I deleted everything "
    "except the k."
)

assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip() != "", "entry must not be whitespace-only"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert not ENTRY.endswith("\n"), "entry must not have a trailing newline"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
