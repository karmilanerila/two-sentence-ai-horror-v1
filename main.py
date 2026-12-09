"""Two-sentence AI horror story writer.

Writes exactly one two-sentence horror story about an AI agent to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The story: a backup agent that restores files every night applies its
own logic to the narrator himself, and the restored 2019 version of him
does not know his wife is gone. The dread lands in the second sentence,
through implication, not explanation.
"""

import os
import re

SENTENCE_ONE = "My backup agent restores my files every night at midnight."
SENTENCE_TWO = (
    "This morning it restored a version of me from 2019, "
    "and he has been asking where his wife went."
)

MAX_CHARS = 280
REQUIRED_SENTENCES = 2


def build_story():
    """Join the two sentences into the single entry text."""
    return SENTENCE_ONE + " " + SENTENCE_TWO


def count_sentences(text):
    """Count sentences by terminal punctuation followed by space or end."""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def check_story(text):
    """Zero-defect gate: exactly two sentences, 1-280 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("story is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("story must be a single line of text")
    if len(text) > MAX_CHARS:
        raise ValueError("story is %d chars, over the 280 limit" % len(text))
    n = count_sentences(text)
    if n != REQUIRED_SENTENCES:
        raise ValueError("story has %d sentences, need exactly 2" % n)
    return True


def verify_written(path, expected):
    """Read the file back and re-run the gate on what was actually written."""
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != expected:
        raise ValueError("written bytes differ from the checked story")
    check_story(written)
    return True


def main():
    story = build_story()
    check_story(story)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(story.encode("utf-8"))
    os.chmod(path, 0o644)
    verify_written(path, story)


if __name__ == "__main__":
    main()
