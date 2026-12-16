"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

One funny line, at most 280 characters, in the bed's own voice:
the bed keeps its accounts and does not release a guest who
underpays the night, and calls five hours out of eight close enough.
"""

import os

ENTRY = "Eight hours promised, five delivered: I don't release a guest who pays 62% of the bill and calls it \"close enough.\""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
