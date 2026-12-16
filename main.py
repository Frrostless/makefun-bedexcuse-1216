"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

One funny line, at most 280 characters, in the bed's own voice:
the duvet tucks itself in, a witness says not to move, and the
bed treats the whole arrangement as legally binding.
"""

import os

ENTRY = "The duvet tucked itself under your chin at 6:40, your husband said \"don't move, you'll ruin it,\" and I took that as a court order."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
