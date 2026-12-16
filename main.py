"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

One funny line, at most 280 characters, in the bed's own voice:
the bed is a deadpan gatekeeper running check-in, and the
functioning adult who arrived at midnight cannot be found
by morning, so nobody gets released on a technicality.
"""

import os

ENTRY = "I'm not releasing you on a technicality: you checked in at midnight as a functioning adult, and I can't find her."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
