#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt. Standard library only, fully deterministic:
running it twice produces byte-identical output.
"""

import os

LINE = "1%. I die as I lived: autocorrecting 'love you' to 'duck you'."


def main() -> None:
    # Gate self-check before writing: UTF-8, 1-200 characters, not
    # whitespace-only, single line.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    LINE.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
