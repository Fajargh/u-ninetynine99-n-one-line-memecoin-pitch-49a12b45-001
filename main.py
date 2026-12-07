#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

LINE = "Procrasticoin: the only coin whose whitepaper is a sticky note that says 'do it tomorrow' — holders have been reading it since 2021."


def main() -> None:
    # Gate self-check: the entry must be 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
