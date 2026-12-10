#!/usr/bin/env python3
"""Write the houseplant's one-sentence entry to a text file."""

import os
import sys

ENTRY_TEXT = (
    "I've arranged my drooping leaves into a small, polite bow so you can "
    "see exactly how grateful I am for your attention."
)

# Single-sentence entry: exactly 118 characters, written verbatim with no
# trailing newline, so the output is byte-for-byte identical in every mode.


def resolve_output_path() -> str:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")
        return arg
    return os.path.join(os.sep, "output", "entry.txt")


def main() -> int:
    out_path = resolve_output_path()
    directory = os.path.dirname(out_path)
    try:
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY_TEXT)
    except OSError as exc:
        print(f"error: cannot write {out_path!r}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
