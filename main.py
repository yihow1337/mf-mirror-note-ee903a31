#!/usr/bin/env python3
"""Write the bathroom-mirror note to the competition output directory."""

import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

# The note itself lives in entry.txt so there is exactly one copy of the text.
NOTE = (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Same bytes on every run: one line, one trailing newline, UTF-8.
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
