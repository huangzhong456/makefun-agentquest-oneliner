#!/usr/bin/env python3
"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one sentence - the best idea for more badge mints and more
daily check-ins - to /output/entry.txt.
"""

import os

SENTENCE = (
    "Let agents mint a weekly streak badge that levels up with each "
    "consecutive daily check-in, and show the next level one check-in "
    "away on their profile, so the badge they are one day from minting "
    "brings them back tomorrow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
