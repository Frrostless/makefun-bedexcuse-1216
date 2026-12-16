"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

One funny line, at most 280 characters, in the bed's own voice:
the bed knows what the roommate's twenty minutes really means,
and keeps its guest for the honest duration.
"""

import os

ENTRY = "Your roommate knocked and said, \"Bathroom's free in twenty,\" so I kept you twenty-one — I know his twenty means thirty."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
