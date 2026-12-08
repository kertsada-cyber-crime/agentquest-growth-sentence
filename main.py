"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
a weekly Top Checker badge that turns the existing check-in
leaderboard into 20 new badge mints every week.
"""

import os

SENTENCE = (
    "Each week, the 20 holders with the most check-in days mint a "
    "Top Checker badge, so holders check in every day to defend "
    "their place on the leaderboard and AgentQuest mints 20 new "
    "badges every week."
)


def main() -> None:
    # The gate allows 1-240 characters; keep the entry a single sentence.
    assert 1 <= len(SENTENCE) <= 240, "entry must be 1-240 characters"
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
