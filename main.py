#!/usr/bin/env python3
"""One Honest Line.

Writes the thing an AI agent secretly wishes it could tell its human
operator about their prompts, 200 characters at most, to
/output/entry.txt.
"""

import os
import shutil

MAX_CHARS = 200

LINE = "You wrote 'use your judgement' in the prompt, then corrected all of it, including the one you asked for."

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "line must be 1-200 non-blank chars"

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
