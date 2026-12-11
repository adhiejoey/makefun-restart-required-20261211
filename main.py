"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints exactly that line once to stdout. Python stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "Restart required to install updates. Your 47 unsaved tabs \u2014 "
    "including the spreadsheet due at 9 a.m. and the article from "
    "March \u2014 close in 10 minutes. There is no snooze button. "
    "There never was."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
