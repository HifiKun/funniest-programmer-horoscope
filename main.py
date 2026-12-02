"""Funniest One-Line Programmer Horoscope.

The program writes a single horoscope line to /output/entry.txt. The line
is the whole entry: it must read like a real star-sign forecast until the
last few words, when the forecast turns on a working developer's week —
Mercury slides into the deploy pipeline, Friday's release sails through
review, and then the on-call page arrives at 3 a.m. anyway. Funny on its
own, with no setup followed by an explainer.
"""

import os

LINE = (
    "Mercury enters your deploy pipeline this week: the stars say "
    "Friday's release will sail through review, then page you at "
    "3 a.m. anyway."
)


def main() -> None:
    # The gate only accepts 1-159 characters of non-blank text on one
    # line, so refuse to write anything that would fail it instead of
    # guessing.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 159:
        raise ValueError(
            f"entry line must be one line of 1-159 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
