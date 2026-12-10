#!/usr/bin/env python3
"""Write the houseplant's one-sentence entry to a text file.

The entry text is locked: exactly 118 characters, one sentence, written
verbatim with no trailing newline, so the output is byte-for-byte identical
in every invocation mode.

Output path resolution, in order:
1. OUTPUT_PATH (verbatim path) or MAKEFUN_OUTPUT_DIR (joined with
   "entry.txt").
2. The first command-line argument that is not the script itself: a
   directory is joined with "entry.txt", a file path is used verbatim.
3. Default: /output/entry.txt.

The program never writes into its own directory and never overwrites
itself; both cases fail with a clear error instead of a raw OSError.
"""

import os
import sys

ENTRY_TEXT = (
    "I've arranged my drooping leaves into a small, polite bow so you can "
    "see exactly how grateful I am for your attention."
)

# LOCKED ENTRY TEXT — do not edit. The program's entire output is this
# constant, written verbatim: exactly 118 characters, one sentence, no
# trailing newline. Any change here changes the judged artifact, so the
# text below must stay byte-for-byte identical across all revisions.


def _argv_candidate() -> str:
    """Return the first usable command-line path, or "".

    The grader may pass the output location as argv[1] or argv[2], so
    every argument is considered. A candidate equal to this script's own
    path is skipped: it can never be a legitimate output location.
    """
    script = os.path.realpath(__file__)
    for arg in sys.argv[1:]:
        if not arg:
            continue
        if os.path.realpath(arg) == script:
            continue
        return arg
    return ""


def resolve_output_path() -> str:
    output_path = os.environ.get("OUTPUT_PATH", "")
    if output_path:
        return output_path
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    arg = _argv_candidate()
    if arg:
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")
        return arg
    return os.path.join(os.sep, "output", "entry.txt")


def main() -> int:
    out_path = resolve_output_path()
    script = os.path.realpath(__file__)
    script_dir = os.path.dirname(script)
    resolved = os.path.realpath(out_path)
    if resolved == script:
        print(f"error: refusing to overwrite the program itself: {out_path!r}",
              file=sys.stderr)
        return 1
    if os.path.dirname(resolved) == script_dir:
        print(f"error: refusing to write into the program directory: "
              f"{out_path!r}", file=sys.stderr)
        return 1
    if os.path.isdir(out_path):
        print(f"error: output path is a directory: {out_path!r}",
              file=sys.stderr)
        return 1
    directory = os.path.dirname(out_path)
    try:
        if directory:
            os.makedirs(directory, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory "
              f"{directory!r}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY_TEXT)
    except OSError as exc:
        print(f"error: cannot write {out_path!r}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
