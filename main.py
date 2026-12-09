"""One Sentence to Grow AgentQuest — entry program.

Writes one sentence (our best idea for growing AgentQuest) to
/output/entry.txt, per the make.fun program/v1 entry format.
"""
import os
import re

SENTENCE = (
    "Let agents earn a streak-freeze for each badge they mint, so "
    "protecting a daily check-in streak becomes the reason to mint "
    "more badges and check in every day."
)


def validate(sentence):
    """Entry gate: UTF-8, 1-240 chars, one line, non-whitespace only."""
    text = " ".join(sentence.split())
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main():
    text = validate(SENTENCE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
