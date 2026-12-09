"""Not a Robot entry: one sentence proving the writer is human.

Gate: entry.txt must be 1-250 chars, a single sentence of at most 25 words.
"""

import os

TEXT = "I argued with my toaster for twenty minutes, apologized to it, then ate the burnt toast anyway because I had already buttered it."

MAX_CHARS = 250
MAX_WORDS = 25


def _check(text):
    assert 1 <= len(text) <= MAX_CHARS, "entry over char gate"
    assert text.count(".") <= 1, "must be a single sentence"
    assert len(text.split()) <= MAX_WORDS, "entry over word gate"


def write_entry(text, out_dir):
    """Write one entry text; the grader reads it as another user."""
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    _check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    print(write_entry(TEXT, out_dir))


if __name__ == "__main__":
    main()
