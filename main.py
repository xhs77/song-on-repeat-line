"""One-line entry: the song on repeat in my headphones the longest.

Validates entry.txt (single line, length limit, sentence punctuation)
and copies it verbatim to /output/entry.txt for scoring.
"""

import os

MAX_CHARS = 200
ENDING_PUNCTUATION = ".!?"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain tabs or control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line[-1] not in ENDING_PUNCTUATION:
        raise ValueError("entry must end with sentence punctuation")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{len(line)}/{MAX_CHARS}: {line}")


if __name__ == "__main__":
    main()
