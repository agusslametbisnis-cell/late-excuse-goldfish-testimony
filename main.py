#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late (make.fun).

Writes exactly one line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — my goldfish sued my alarm clock for noise, and I had to testify."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
