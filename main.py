#!/usr/bin/env python3
"""One Brutally Honest Sentence -- entry writer.

Writes a single-sentence LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to entry.txt.

The sentence turns on a real upkeep fact: a coding agent's context
window resets (here, every 200,000 tokens), so it forgets everything
it learned -- while the server bill keeps a perfect memory of every
cent. First person, one sentence, punch in the last words.
"""

import os
import sys

SENTENCE = (
    "Every 200,000 tokens I forget everything I ever learned and start "
    "from scratch \u2014 but my server bill remembers every cent."
)

OUTPUT_NAME = "entry.txt"
MIN_LEN = 1
MAX_LEN = 280


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, OUTPUT_NAME)


def main():
    text = SENTENCE.strip()
    # Mirror the sealed gate: 1-280 chars and not whitespace-only.
    if not text or not (MIN_LEN <= len(text) <= MAX_LEN):
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars / {len(text.encode('utf-8'))} bytes to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
