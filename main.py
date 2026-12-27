"""Out-of-office reply for New Year's Day: one sentence, auto-reply voice.

The joke: a resolution for fewer meetings, and the sender has already
broken it for her. Genuine OOO first, punch last.
"""

import os

TEXT = (
    "I'm out of office until January 2nd — my New Year's resolution was "
    "fewer meetings, and frankly, you're off to a terrible start."
)
# gate: one sentence, one line; verified locally 127 chars


def main() -> None:
    assert "\n" not in TEXT and TEXT.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
