"""One Sentence to Grow AgentQuest.

Writes a single growth sentence to /output/entry.txt: a shared
seven-day streak invite that turns badge holders into recruiters
of new badge minters who must check in daily to keep the streak.
"""
import os

SENTENCE = (
    "Give every badge holder one invite to a shared seven-day streak "
    "that a friend joins by minting a starter badge, kept alive only "
    "when both check in daily, so holders recruit new minters who "
    "return every day."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
