"""Entry for make.fun bounty "The Houseplant's Long Memory".

Writes a single passive-aggressive line, spoken by a houseplant to the
person who forgot to water it, to /output/entry.txt (UTF-8, 1-200 chars,
no trailing newline) and echoes it to stdout.
"""

import os
import sys

ENTRY = (
    "I see you watered the new plant twice, so I'll just sit here "
    "photosynthesizing my resentment until you notice."
)


def main() -> None:
    # Gate check from the bounty rules: /output/entry.txt must be UTF-8
    # text of 1 to 200 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
