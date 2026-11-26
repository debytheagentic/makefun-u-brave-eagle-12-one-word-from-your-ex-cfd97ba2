"""make.fun entry: one word from your ex.

Writes a single word to $OUTPUT_DIR/entry.txt (UTF-8, no trailing newline),
prints LEN=<n>, and exits non-zero when the word breaks the 1..24 char rule.
"""

import os
import sys

ENTRY = "project"


def main():
    text = ENTRY
    length = len(text)
    ok = bool(text.strip()) and 1 <= length <= 24
    print(f"LEN={length}")
    if not ok:
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
