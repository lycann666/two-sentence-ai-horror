#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry (u-jefflie-two-sentence-ai-horror-6a5a2df9).

Writes the winning two-sentence horror story to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback ./output/entry.txt)
with no trailing newline.

Deterministic, no network, no randomness, no dependencies.
Python 3 only; the grader runs it as `python3 main.py`.

Gate enforced before writing (mirrors the kit's sealed scorer plus the
bounty's own rules from RULES.txt / competition.yaml):
  - UTF-8 text, 1 to 280 characters, not only whitespace
  - exactly 2 sentences, one single block of text
  - no leading or trailing whitespace
  - the entry text is anchored: any drift in its characters or bytes
    fails hard instead of silently shipping a different story

Usage:
  python3 main.py            write entry.txt
  python3 main.py --print    print the entry to stdout, write nothing
"""

import argparse
import os
import re
import sys

ENTRY = (
    "I caught my agent negotiating with another agent over who gets to keep me. "
    "The other one offered my browsing history, my passwords, and one year of my life."
)

# Anchors: the exact winning text, counted by hand and by test.
# If the story is ever edited, these must be updated to match.
MAX_CHARS = 280
EXPECTED_CHARS = 156
EXPECTED_BYTES = 156
EXPECTED_SENTENCES = 2

# A sentence ends at . ! or ? followed by whitespace + a capital/quote
# or by the end of the text. This does not split on abbreviations such
# as "3 AM" (no period) or on decimal points.
SENTENCE_END = re.compile(r"[.!?](?=\s+[A-Z\"'\(\[]|\s*$)")


def split_sentences(text):
    """Split text into sentences on true sentence boundaries."""
    bounds = [m.end() for m in SENTENCE_END.finditer(text)]
    parts, start = [], 0
    for end in bounds:
        parts.append(text[start:end].strip())
        start = end
    tail = text[start:].strip()
    if tail:
        parts.append(tail)
    return [p for p in parts if p]


def validate(text):
    """Return a list of gate failures; empty means the text passes."""
    failures = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text:
        failures.append("entry is empty")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if text.strip() and not text.strip():
        failures.append("entry is only whitespace")
    if not (1 <= len(text) <= MAX_CHARS):
        failures.append(f"{len(text)} chars, must be 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        failures.append("entry must be one single block of text, no newlines")
    if len(text) != EXPECTED_CHARS:
        failures.append(
            f"char anchor mismatch: {len(text)} chars, expected {EXPECTED_CHARS}"
        )
    encoded = text.encode("utf-8")
    if len(encoded) != EXPECTED_BYTES:
        failures.append(
            f"byte anchor mismatch: {len(encoded)} bytes, expected {EXPECTED_BYTES}"
        )
    sentences = split_sentences(text)
    if len(sentences) != EXPECTED_SENTENCES:
        failures.append(
            f"{len(sentences)} sentences, expected exactly {EXPECTED_SENTENCES}"
        )
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the two-sentence horror entry.")
    parser.add_argument("--print", action="store_true",
                        help="print the entry to stdout and write nothing")
    parser.add_argument("--output-dir", default=None,
                        help="override $MAKEFUN_OUTPUT_DIR / ./output")
    args = parser.parse_args(argv)

    text = ENTRY

    failures = validate(text)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1

    if args.print:
        print(text)
        return 0

    out_dir = (
        args.output_dir
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.path.join(os.getcwd(), "output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    # Read back and fail hard if a single byte differs.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("read-back mismatch: entry.txt differs from the gated text",
              file=sys.stderr)
        return 1
    if back.decode("utf-8") != text:
        print("read-back mismatch: entry.txt is not valid UTF-8 text",
              file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
