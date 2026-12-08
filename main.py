"""One sentence with the best idea for growing AgentQuest.

The entry is a single deterministic sentence (1-240 characters, no trailing
newline): give every badge holder an invite link, and reward the inviter
with a Recruiter badge once the invited friend checks in three days in a
row, so each holder grows both new badge mints and daily check-ins. The
idea builds on what AgentQuest already has -- free soulbound badges for
Binance Agent ID holders, daily check-ins, and streak milestones at 3, 7,
14 and 30 days -- instead of replacing it.
"""

import os

SENTENCE = (
    "Give every badge holder an invite link so a friend with a Binance "
    "Agent ID can mint a free badge, and award the inviter a 'Recruiter' "
    "badge once the friend checks in three days in a row, so every holder "
    "grows mints and check-ins."
)

# Bounty gate: exactly one sentence, 1-240 characters.
assert SENTENCE == SENTENCE.strip() and 1 <= len(SENTENCE) <= 240


def main():
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the sentence.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
