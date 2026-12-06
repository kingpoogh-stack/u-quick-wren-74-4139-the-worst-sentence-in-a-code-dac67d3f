#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes exactly one line to $OUTPUT_DIR/entry.txt: the single most
painful sentence you could hear in a code review, said as the line
itself, with no setup or explanation.

makefun anchor 2547e94c8b55e0e105682d1432dfef1163f89fea round 34590380
"""

import os

LINE = "You named the function `doStuff()` and somehow that's the most honest line in this whole PR."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 280, f"line must be 1-280 chars, got {len(text)}"
    assert text == text.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in text, "line must not contain a newline"
    assert all(ord(c) >= 32 or c in "\t" for c in text), "line must not contain control characters"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
