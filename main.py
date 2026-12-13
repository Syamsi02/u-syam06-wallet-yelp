"""Your wallet's one-line Yelp review of your spending.

Writes the entry line to /output/entry.txt when that directory exists,
otherwise prints it. Pure standard library.
"""

import os

ENTRY = (
    "★☆☆☆☆ I held a whole paycheck on Friday; by Sunday I'm two receipts, "
    "a loyalty card for a gym he's never entered, and 47 cents he calls "
    "'the emergency fund.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
