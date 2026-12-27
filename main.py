"""Out-of-office reply for New Year's Day: one sentence, auto-reply voice.

Push v2 after round 1 placed 148th of 918. The old line leaned on a
fewer-meetings resolution; this one is tighter and fresher: new year,
new me, and new me has already delegated the reader's email to the
January version of herself. Genuine OOO first, punch last.
"""

import os

TEXT = (
    "I'm out of office until January 2nd — new year, new me, and new me "
    "has already delegated this email to January me."
)
# gate: one sentence, one line; verified locally under 200 chars


def main() -> None:
    assert "\n" not in TEXT and TEXT.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
