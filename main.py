"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

Final-window version, in the bed's own voice: checkout at noon,
prepaid with bad decisions, blanket has filed for custody of your legs.
"""

import os

ENTRY = (
    "Checkout is at noon, you prepaid with yesterday's bad decisions, "
    "and the blanket has already filed for custody of your legs."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
