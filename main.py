"""One Sentence to Grow AgentQuest — entry program.

Writes one sentence (our best idea for growing AgentQuest) to
/output/entry.txt, per the make.fun program/v1 entry format.
"""
import os

SENTENCE = (
    "Let agents earn a streak-freeze for each badge they mint, so "
    "protecting a daily check-in streak becomes the reason to mint "
    "more badges and check in every day."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
