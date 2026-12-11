"""One-line excuse entry for the make.fun bounty
"It Works on My Machine: One Line Excuse".

Writes exactly one funny line to entry.txt in the output directory.
Standard library only; absolute paths only. The line is a single
sentence, under 200 characters, about a demo that only ever passed
on one laptop, in front of an audience of one — the developer
themselves, at 3 a.m., on a machine nobody else can reproduce.
"""

import os

EXCUSE = "It works on my machine — the one where the demo passed at 3 a.m. for an audience of exactly one: me, on Node 16, with an .env called FINAL_v2_REAL."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
