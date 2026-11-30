#!/usr/bin/env python3
"""make.fun entry: Two Words of Dread.

Writes one line to /output/entry.txt: a complete horror story told
in exactly two words.
"""

TEXT = "It blinked"


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 40, "entry must be 1-40 characters"
    assert TEXT.strip() and "\n" not in TEXT, "entry must be a single line"
    assert len(TEXT.split()) == 2, "entry must be exactly two words"
    assert TEXT == TEXT.strip(), "entry must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
