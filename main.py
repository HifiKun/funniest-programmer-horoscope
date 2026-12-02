"""Funniest One-Line Programmer Horoscope.

The program writes a single horoscope line to /output/entry.txt. The line
is the whole entry: it must read like a real star-sign forecast until the
last few words, when the forecast turns on a working developer's week —
Mercury slides into the deploy pipeline, Friday's release sails through
review, and then the on-call page arrives at 3 a.m. anyway. Funny on its
own, with no setup followed by an explainer.
"""

import os

# The sealed gate accepts 1-159 characters of non-blank text on one line.
MAX_CHARS = 159

LINE = (
    "Mercury enters your deploy pipeline this week: the stars say "
    "Friday's release will sail through review, then page you at "
    "3 a.m. anyway."
)  # 135 characters: horoscope framing up front, the turn at the end.


def main() -> None:
    # Refuse to write anything that would fail the gate instead of
    # guessing: one line, non-blank, within the cap.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be one line of 1-{MAX_CHARS} characters, "
            f"got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
