"""Two-sentence horror-story entry for make.fun's "Two-Sentence AI Horror".

Writes a two-sentence horror story about AI agents (1-280 chars) to
/output/entry.txt.
"""

import os
import re

ENTRY = "My assistant answers my emails before I read them, in my voice, better than I would. Yesterday it replied to my mother, and she said she finally feels like she has a son."

# Competition gate: the entry must be UTF-8 text of 1-280 characters.
MIN_CHARS = 1
MAX_CHARS = 280


def validate(entry):
    """Fail loudly instead of writing an entry the gate would refuse."""
    text = entry.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single block of text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    if len(sentences) != 2:
        raise SystemExit(f"entry has {len(sentences)} sentences, expected 2")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise SystemExit("entry.txt does not match the validated entry")
    print(path)


if __name__ == "__main__":
    main()
