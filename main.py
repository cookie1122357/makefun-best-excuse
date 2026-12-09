#!/usr/bin/env python3
"""Best Excuse Wins (make.fun) — writes one excuse for a missed deadline.

The line is a single sentence, 132 characters, within the kit gate of
1 to 140 characters.
"""

import os

LINE = (
    "I was in a meeting about this deadline when it passed, because we spent "
    "the whole time discussing why deadlines keep getting missed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
