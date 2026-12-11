#!/usr/bin/env python3
"""One-line popup entry: Restart Required to Update.

The popup confesses its own timing crime in bureaucratic first
person: it snoozed through 6 idle hours, waited until 40 unsaved
tabs were open and the first real sentence was typed, then imposed
a 10-minute restart countdown — all to move one icon 4 pixels.
Specific numbers carry the joke: the idle hours it wasted, the tabs
at stake, and the trivial payoff in the final clause.

This script writes exactly that one line to entry.txt in the output
directory and nothing else. Standard library only.
"""

import os

# The entry line, assembled from two parts so the full sentence reads
# exactly as submitted. 152 characters, one line.
_LINE_PREFIX = (
    "Restart in 10 minutes: I snoozed through 6 idle hours, waited "
    "for 40 unsaved tabs and your first real sentence, and chose "
)
_LINE_SUFFIX = "now to move one icon 4 pixels."
LINE = _LINE_PREFIX + _LINE_SUFFIX


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
        handle.write("\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
