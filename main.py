"""Write one funny out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "I'm out of the office until Monday. "
    "Please direct all urgent emails to my houseplant \u2014 "
    "it has more authority than I do."
)


def main() -> None:
    # The gate allows 1 to 200 characters, not only whitespace, one line.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
