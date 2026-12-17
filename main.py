"""Write one short excuse text to /output/entry.txt.

Deterministic and dependency-free: the line was selected offline from
dozens of candidates with a proxy judge using the published brief
(funniest, most relatable, most original; believable as a real text
to a boss after oversleeping by two hours).
"""

import os

ENTRY = (
    "Sorry boss, I hit snooze with the confidence of a man who owns "
    "the company. I do not. Two hours late, coffee's on me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
