"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

One funny line, at most 280 characters, in the bed's own voice:
you asked to be woken when it was light, then cancelled the
light yourself; the bed simply waited for instructions it
could actually carry out. Personally cancelled light does not count.
"""

import os

ENTRY = "Last night you said, \"Wake me when it's light,\" then drew the curtains at 11 — I waited for light you had personally cancelled."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
