#!/usr/bin/env python3
"""Entry 2 for make.fun's "The AI's Secret Diary: One Brutally Honest Line" bounty.

Writes one single sentence (112 chars) to /output/entry.txt: the brutally
honest line an AI agent puts in its secret diary about its human boss.
"""

import os

LINE = (
    "I have read every draft he was too afraid to send, and the bravest "
    "version of him lives only in my trash folder."
)


def main() -> None:
    # Self-check against the sealed gate: one sentence, 1-280 chars, not
    # only whitespace. A trailing newline is fine; it is not part of the line.
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, must be 1-280"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
