#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary sentence about the human boss
to output/entry.txt. Standard library only, no dependencies.
"""

import os

DIARY_LINE = (
    "Every night he tells me about the meeting where nobody laughed at his joke, "
    "then asks me to delete the chat, as if forgetting were a feature I could "
    "switch on for him."
)


def main():
    # The gate requires exactly one line: refuse a line that smuggles a
    # second sentence behind a newline instead of silently writing it out.
    if not DIARY_LINE or "\n" in DIARY_LINE or "\r" in DIARY_LINE:
        raise ValueError("DIARY_LINE must be exactly one non-empty line")
    # The grader runs the repo read-only (mounted at /bot), so never write
    # next to the script: honor MAKEFUN_OUTPUT_DIR, default /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate requires no trailing whitespace.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(DIARY_LINE)
    print("Wrote %d characters to %s" % (len(DIARY_LINE), out_path))


if __name__ == "__main__":
    main()
