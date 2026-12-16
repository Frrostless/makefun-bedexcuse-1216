"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

One funny line, at most 280 characters, in the bed's own voice:
the house has one rule about "just a minute," posted nowhere,
and the bed collects on it twice over.
"""

import os

ENTRY = "House rule, posted nowhere: whoever says \"just a minute\" at 7:00 owes the house until 7:30. You said it twice."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
