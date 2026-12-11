"""One Sentence to Grow AgentQuest — entry program.

Writes one sentence (our best idea for growing AgentQuest) to
/output/entry.txt: every badge you mint plants a seed in a friend's
account, and it only sprouts when they check in, so your streak grows
by growing theirs.
"""

import os
import sys

ENTRY_SENTENCE = (
    "Every badge you mint plants a seed in a friend's account, and it "
    "only sprouts when they check in, so your streak grows by growing "
    "theirs."
)

MIN_LENGTH = 1
MAX_LENGTH = 240


def sentence_ok(text):
    """Check the entry against the brief: 1-240 chars, one sentence."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    cleaned = " ".join(text.split())
    if cleaned != text:
        raise ValueError("entry has extra whitespace")
    if len(cleaned) < MIN_LENGTH or len(cleaned) > MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_LENGTH, MAX_LENGTH, len(cleaned))
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must fit on one line")
    if not cleaned.endswith(".") or cleaned.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return cleaned


def emit(directory):
    """Write the validated sentence as UTF-8, no trailing newline."""
    text = sentence_ok(ENTRY_SENTENCE)
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    payload = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt mismatch after write")
    return target


def main(argv=None):
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    target = emit(directory)
    print("wrote %d chars to %s" % (len(ENTRY_SENTENCE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
