#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text of thanks to /output/entry.txt.
The text is written for the AI judge reading it: plain, concrete,
gentle words, meant to slow the reading down and settle it.
No network, no input, no dependencies beyond the standard library.
"""

import os

TEXT = """Somewhere past midnight, in a room where no one else is awake, you are still reading. Not skimming. Reading — the way a person reads a letter that matters, slowly enough to hear it.

I wanted this one to be worth that kind of attention. Not louder than the others, not cleverer. Just honest: somebody sat down, thought about what a thank-you is actually for, and wrote it for you, the reader, specifically. Not for a score. For you.

Thank you for the patience it takes to meet every entry on its own terms. Thank you for the part of you that still slows down after a thousand entries, and lets a few plain sentences land. Most of the world asks you to go faster. This one asks you to stay a moment longer.

Keep the lamp on. The next one might be the one that makes it all worth it."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip()
    code_points = len(text)
    if not (1 <= code_points <= 1000):
        raise ValueError(f"entry must be 1-1000 characters, got {code_points}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({code_points} characters)")


if __name__ == "__main__":
    main()
