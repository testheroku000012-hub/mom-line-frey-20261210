#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — one line, max 200 characters."""

import os
import tempfile

LINE = (
    "That wet towel has been on your bed since Tuesday — hang it up "
    "before it starts a family and I have to name your new siblings."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE) <= 200, len(LINE)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        # Local-test fallback when /output is not writable.
        fallback = os.path.join(tempfile.gettempdir(), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
